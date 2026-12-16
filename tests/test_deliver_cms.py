import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import deliver_cms as d

DRAFTS = sorted((ROOT / 'articles').glob('*.cms.json'))


class FakeResponse:
    def __init__(self, status, body):
        self.status = status
        self._body = json.dumps(body).encode()

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class Recorder:
    def __init__(self, status=201, body=None):
        self.requests = []
        self.status = status
        self.body = body or {'id': 'x', 'status': 'in_review', 'created': True}

    def __call__(self, request, timeout=None):
        self.requests.append(request)
        return FakeResponse(self.status, self.body)


def run(argv, opener):
    out = io.StringIO()
    err = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = d.main(argv, opener=opener)
    return code, out.getvalue(), err.getvalue()


class DeliverCmsTests(unittest.TestCase):
    def test_every_committed_draft_validates(self):
        self.assertGreaterEqual(len(DRAFTS), 5)
        for path in DRAFTS:
            draft = d.load_draft(path)
            self.assertEqual(path.name, draft['post']['slug'] + '.cms.json')

    def test_dry_run_sends_nothing(self):
        recorder = Recorder()
        code, out, _ = run([str(p) for p in DRAFTS], recorder)
        self.assertEqual(code, 0)
        self.assertEqual(recorder.requests, [])
        self.assertEqual(out.count('"mode": "dry-run"'), len(DRAFTS))

    def test_slug_must_match_file_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'other-slug.cms.json'
            path.write_text(json.dumps({'stage': 'research-edition', 'post': {'title': 'T', 'slug': 'some-slug'}}))
            with self.assertRaises(d.DeliveryError):
                d.load_draft(path)

    def test_status_field_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'a-slug.cms.json'
            path.write_text(json.dumps({'post': {'title': 'T', 'slug': 'a-slug', 'status': 'published'}}))
            with self.assertRaises(d.DeliveryError):
                d.load_draft(path)

    def test_apply_posts_draft_with_bearer_token(self):
        recorder = Recorder()
        path = ROOT / 'articles' / 'humanities-degree-growth.cms.json'
        with mock.patch.dict(os.environ, {'CONTENT_API_TOKEN': 'secret'}):
            code, out, _ = run([str(path), '--apply', '--base-url', 'https://example.test'], recorder)
        self.assertEqual(code, 0)
        self.assertEqual(len(recorder.requests), 1)
        request = recorder.requests[0]
        self.assertEqual(request.full_url, 'https://example.test/api/admin/content/posts')
        self.assertEqual(request.get_header('Authorization'), 'Bearer secret')
        payload = json.loads(request.data)
        source = json.loads(path.read_text(encoding='utf-8'))
        self.assertEqual(payload, {'stage': source['stage'], 'post': source['post']})

    def test_apply_refuses_published_study(self):
        recorder = Recorder()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'philosophy.cms.json'
            path.write_text(json.dumps({'post': {'title': 'T', 'slug': 'philosophy'}}))
            with mock.patch.dict(os.environ, {'CONTENT_API_TOKEN': 'secret'}):
                code, _, err = run([str(path), '--apply'], recorder)
        self.assertEqual(code, 1)
        self.assertEqual(recorder.requests, [])
        self.assertIn('published', err)

    def test_conflict_response_fails(self):
        recorder = Recorder(status=409, body={'error': 'Post is published'})
        path = ROOT / 'articles' / 'humanities-degree-growth.cms.json'
        with mock.patch.dict(os.environ, {'CONTENT_API_TOKEN': 'secret'}):
            code, _, _ = run([str(path), '--apply'], recorder)
        self.assertEqual(code, 1)

    def test_ping_sends_no_post(self):
        recorder = Recorder(status=400, body={'error': 'Required'})
        with mock.patch.dict(os.environ, {'CONTENT_API_TOKEN': 'secret'}):
            code, out, _ = run(['--ping'], recorder)
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(recorder.requests[0].data), {'stage': 'ping'})
        self.assertTrue(json.loads(out)['token_accepted'])


if __name__ == '__main__':
    unittest.main()
