"""Deliver an article draft (articles/<slug>.cms.json) to the PrepSavvy CMS as a draft.

Dry run by default: validates the file and prints what would be sent.
--apply sends it to POST /api/admin/content/posts, which creates or updates
the post by slug as status in_review (a draft in /admin/blog). The endpoint
never schedules or publishes and refuses to overwrite a scheduled or
published post. --ping checks the token without sending a post.

Token: CONTENT_API_TOKEN, or --token-file (default
H:/My Drive/Infra/prepsavvy/content-api/CONTENT_API_TOKEN.txt).
Base URL: PREPSAVVY_BASE_URL, default https://prepsavvy.ai.
Standard library only.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_TOKEN_FILE = Path('H:/My Drive/Infra/prepsavvy/content-api/CONTENT_API_TOKEN.txt')
ENDPOINT = '/api/admin/content/posts'
SLUG_RE = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
LINK_RE = re.compile(r'\]\((https?://[^)\s]+)\)')


class DeliveryError(Exception):
    pass


def load_draft(path):
    path = Path(path)
    try:
        doc = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as err:
        raise DeliveryError(f'{path}: cannot read JSON ({err})')
    if not isinstance(doc, dict) or not isinstance(doc.get('post'), dict):
        raise DeliveryError(f'{path}: expected {{"stage": ..., "post": {{...}}}}')
    stage = doc.get('stage') or 'deliver'
    if not isinstance(stage, str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,40}', stage):
        raise DeliveryError(f'{path}: stage must be 1 to 40 letters, digits, hyphens or underscores')
    post = doc['post']
    title = post.get('title')
    slug = post.get('slug')
    if not isinstance(title, str) or not title.strip():
        raise DeliveryError(f'{path}: post.title is required')
    if not isinstance(slug, str) or not SLUG_RE.fullmatch(slug):
        raise DeliveryError(f'{path}: post.slug must be lowercase letters, digits and single hyphens')
    expected = path.name[:-len('.cms.json')] if path.name.endswith('.cms.json') else None
    if expected is not None and expected != slug:
        raise DeliveryError(f'{path}: post.slug "{slug}" does not match the file name "{expected}"')
    if 'status' in post:
        raise DeliveryError(f'{path}: post.status must be absent; delivery always lands as a draft')
    return {'stage': stage, 'post': post}


def study_for(slug, studies):
    for study in studies:
        source = study.get('article_source') or ''
        if study.get('id') == slug or Path(source).name == f'{slug}.md':
            return study
    return None


def summary(draft, study):
    post = draft['post']
    body = post.get('bodyMd') or ''
    return {
        'slug': post['slug'],
        'title': post['title'],
        'stage': draft['stage'],
        'study': study.get('id') if study else None,
        'study_status': study.get('status') if study else None,
        'body_chars': len(body),
        'body_sha256': hashlib.sha256(body.encode('utf-8')).hexdigest(),
        'hero_asset_id': post.get('heroAssetId'),
        'author_id': post.get('authorId'),
        'sources': len(post.get('sources') or []),
        'links': sorted(set(LINK_RE.findall(body))),
    }


def check_links(urls, opener=urllib.request.urlopen):
    results = {}
    for url in urls:
        request = urllib.request.Request(url, method='HEAD', headers={'User-Agent': 'prepsavvy-blog-deliver'})
        try:
            with opener(request, timeout=20) as response:
                results[url] = response.status
        except urllib.error.HTTPError as err:
            results[url] = err.code
        except (urllib.error.URLError, OSError) as err:
            results[url] = f'error: {err}'
    return results


def read_token(token_file):
    token = os.environ.get('CONTENT_API_TOKEN', '').strip()
    if token:
        return token
    path = Path(token_file)
    if not path.is_file():
        raise DeliveryError(f'CONTENT_API_TOKEN is not set and {path} does not exist')
    token = path.read_text(encoding='utf-8').strip()
    if not token:
        raise DeliveryError(f'{path} is empty')
    return token


def post_json(url, token, payload, opener=urllib.request.urlopen):
    data = json.dumps(payload).encode('utf-8')
    request = urllib.request.Request(url, data=data, method='POST', headers={
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json',
        'User-Agent': 'prepsavvy-blog-deliver',
    })
    try:
        with opener(request, timeout=60) as response:
            return response.status, json.loads(response.read().decode('utf-8') or '{}')
    except urllib.error.HTTPError as err:
        body = err.read().decode('utf-8', 'replace')
        try:
            return err.code, json.loads(body)
        except ValueError:
            return err.code, {'error': body[:500]}


def main(argv=None, opener=urllib.request.urlopen):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('drafts', nargs='*', help='articles/<slug>.cms.json files')
    parser.add_argument('--apply', action='store_true', help='Send each draft to the CMS (lands as in_review)')
    parser.add_argument('--ping', action='store_true', help='Check the token and endpoint without sending a post')
    parser.add_argument('--check-links', action='store_true', help='Report the HTTP status of every link in each body')
    parser.add_argument('--allow-published-study', action='store_true',
                        help='Deliver even when studies.json marks the study published')
    parser.add_argument('--token-file', default=str(DEFAULT_TOKEN_FILE))
    parser.add_argument('--base-url', default=os.environ.get('PREPSAVVY_BASE_URL', 'https://prepsavvy.ai'))
    args = parser.parse_args(argv)
    url = args.base_url.rstrip('/') + ENDPOINT

    if args.ping:
        status, body = post_json(url, read_token(args.token_file), {'stage': 'ping'}, opener)
        ok = status == 400 and body.get('error') == 'Required'
        print(json.dumps({'endpoint': url, 'http_status': status, 'response': body, 'token_accepted': ok}))
        return 0 if ok else 1
    if not args.drafts:
        parser.error('give at least one articles/<slug>.cms.json file, or --ping')

    studies = json.loads((ROOT / 'studies.json').read_text(encoding='utf-8'))
    token = read_token(args.token_file) if args.apply else None
    failures = 0
    for name in args.drafts:
        try:
            draft = load_draft(name)
            study = study_for(draft['post']['slug'], studies)
            info = summary(draft, study)
            if args.check_links:
                info['link_status'] = check_links(info['links'], opener)
            if not args.apply:
                print(json.dumps({'mode': 'dry-run', **info}, indent=2))
                continue
            if study and study.get('status') == 'published' and not args.allow_published_study:
                raise DeliveryError(f'{name}: studies.json marks "{study["id"]}" published; pass --allow-published-study to send it anyway')
            status, body = post_json(url, token, {'stage': draft['stage'], 'post': draft['post']}, opener)
            print(json.dumps({'mode': 'apply', 'slug': info['slug'], 'body_sha256': info['body_sha256'],
                              'http_status': status, 'response': body}, indent=2))
            if status not in (200, 201):
                failures += 1
        except DeliveryError as err:
            print(f'error: {err}', file=sys.stderr)
            failures += 1
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
