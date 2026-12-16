# Research to blog pipeline

This runbook covers how a PrepSavvy research study moves from source collection to a published post on https://prepsavvy.ai/blog. Each stage names the owning repository, the command and the output.

## Stages

| Stage | Repository | Command or surface | Output |
|---|---|---|---|
| 0. Content plan | None (review with Mark) | Content plan reviewed with Mark; one example article approved outside the CMS | Approval to write article text |
| 1. Collection | `prepsavvy/intelligence` (`research/`) | `python -m research ...` collectors; GitHub workflow `university-research.yml` | Append-only BigQuery snapshots in `prepsavvy-prod.prepsavvy_research`; source bytes in `gs://prepsavvy-prod-research-raw`; private evidence in ignored `research/output/` |
| 2. Frozen edition | `prepsavvy/prepsavvy-blog` | Copy the reviewed export into `data/<study>/<edition>/` with `manifest.json` and `README.md` | Immutable public inputs with SHA-256 hashes |
| 3. Analysis and charts | `prepsavvy/prepsavvy-blog` | `scripts/<study>.py` calculators and chart renderers; `tests/`; CI `Reproduce research release` | `analysis/<study>/<edition>/`, `figures/<study>/<edition>/` (PNG and SVG) |
| 4. Article draft | `prepsavvy/prepsavvy-blog` | `articles/<slug>.md`, `articles/<slug>.sources.json`, `articles/<slug>.cms.json`; `studies.json` entry with `status: article_draft` | CMS payload with body, metadata and sources |
| 5. CMS draft | `prepsavvy/prepsavvy-blog` to `prepsavvy/prepsavvy` | `python scripts/deliver_cms.py articles/<slug>.cms.json --apply` calls `POST /api/admin/content/posts` | Post in `/admin/blog` with status `in_review`, revision actor `pipeline:<stage>` |
| 6. Edit and publish | `prepsavvy/prepsavvy` admin | `https://prepsavvy.ai/admin/blog/<post id>`; Mark publishes | Status `published`, public at `/blog/<slug>` |
| 7. Release record | `prepsavvy/prepsavvy-blog` | Set `studies.json` status to `published` with the article URL; `python scripts/release_manifest.py` | Updated README table, `studies.json`, `release-manifest.json` |

## Stage 0: content plan

1. No article text is generated, and nothing is delivered to the CMS, before Mark has reviewed a content plan and approved one example article shown outside the CMS.
2. Every later delivery and every publication still needs Mark's go.

## Stage 1: collection (`prepsavvy/intelligence`)

Run from the intelligence repository root. Credentials: `H:/My Drive/Infra/prepsavvy/gcp/prepsavvy-prod-sa.json` (BigQuery, archive bucket) and `H:/My Drive/Infra/prepsavvy/openalex/OPENALEX_API_KEY.txt`. Omitting `--apply` acquires and validates without writing to BigQuery.

```powershell
python -m pip install -r research/requirements.txt
python -m unittest discover -s research/tests -v
python -m research migrate
python -m research collect catalog --apply
python -m research collect ipeds --years=2021,2024 --apply
python -m research collect leiden --periods=2015,2020 --apply
python -m research collect openalex --years=2020,2023 --fields=20 --apply
python -m research collect scholarships --apply
python -m research evidence
python -m research status
```

Per-study collectors:

| Study | Collector | Notes |
|---|---|---|
| Philosophy journal index | `python -m research.philosophy_rankings --apply` | Replay with `--run-id RUN_ID` |
| Department journal studies (economics, political science, psychology) | `python -m research departments --all --edition <date> --apply`; export with `python -m research.department_export --study <id> --edition <date>` | Configs in `research/department-studies/` |
| Humanities degree growth | `python -m research.humanities_growth --years 2021,2024 --output <dir>` | IPEDS award level 5, first major |
| ACT scholarship tiers | `python -m research.funding.merit_pilot --apply` | Workflow job `merit-scholarships` |
| Test-optional scholarships | `python -m research.funding.merit_expansion --fresh --apply` | Workflow job `merit-expansion`; fails closed with `Official policy conditions changed` when a frozen condition changes upstream |
| Philosophy graduate earnings | `python -m research.outcomes.philosophy --capture-handoff --edition <date>` (local; College Scorecard returns HTTP 403 to hosted runners) | Cloud replay: workflow job `philosophy-outcomes` with `scorecard_handoff_sha256` |
| Philosophy PhD decision | `python -m research.doctorates.sed --edition <date> --apply` | Workflow job `philosophy-doctorates` |

Hosted refresh: GitHub workflow `University research snapshots` (`.github/workflows/university-research.yml`) runs on manual dispatch only. Inputs: `source_group` (`all`, `merit-scholarships`, `merit-expansion`, `philosophy-outcomes`, `philosophy-doctorates`), `refresh_sources`, `cadence`, `scorecard_handoff_sha256`.

```powershell
gh workflow run university-research.yml -R prepsavvy/intelligence -f source_group=all
```

Receipts for each study are written to `docs/research/` in the intelligence repository.

## Stage 2: frozen edition (`prepsavvy/prepsavvy-blog`)

1. Create `data/<study>/<edition>/` with the exported inputs, a `manifest.json` that records the SHA-256 of every input file and the upstream source snapshot, and a `README.md` with the definition, provenance, limitations and reproduction commands.
2. Inputs are never edited after release. A correction is a new edition directory.

## Stage 3: analysis and charts (`prepsavvy/prepsavvy-blog`)

Run from the repository root with Python 3.11 or newer. Each command must exit 0 and leave `git status` clean.

```powershell
python -m pip install -r requirements.txt
python scripts/verify.py
python -m unittest discover -s tests -v
python scripts/graphs.py
python scripts/editorial_analysis.py
python scripts/graphs_v3.py
python scripts/profiles.py
python scripts/humanities_growth.py --data data/humanities-growth/2026-10-26 --output analysis/humanities-growth/2026-10-26
python scripts/humanities_graphs.py --data data/humanities-growth/2026-10-26 --output figures/humanities-growth/2026-10-26
python scripts/merit_scholarships.py
python scripts/philosophy_outcomes.py
python scripts/doctorate_decision.py
python -S scripts/test_optional_scholarships.py
python scripts/test_optional_scholarships.py --render
cd data/economics/2026-10-27; python calculate.py
```

A new study adds `scripts/<study>.py`, `tests/test_<study>.py`, its steps to `.github/workflows/reproduce.yml`, and an entry in `studies.json` with `id`, `edition`, `status`, `data` and `reproduce`.

Charts are referenced from article bodies at `https://raw.githubusercontent.com/prepsavvy/prepsavvy-blog/main/figures/<study>/<edition>/<name>.png`. Push the figures before delivering the article that references them.

## Stage 4: article draft (`prepsavvy/prepsavvy-blog`)

Files per article:

| File | Content |
|---|---|
| `articles/<slug>.md` | Reader copy with YAML front matter (`title`, `seo_title`, `description`, `primary_keyword`, `slug`, `date`, `status`) |
| `articles/<slug>.sources.json` | Numbered source notes |
| `articles/<slug>.cms.json` | CMS payload: `{"stage": "research-edition", "post": {...}}` |

`post` fields accepted by the CMS (`postFieldsSchema` in `prepsavvy/prepsavvy` `lib/content/service.ts`): `title`, `slug`, `dek`, `bodyMd`, `contentType` (`research`), `tags`, `clusterId`, `primaryKeyword`, `secondaryKeywords`, `market`, `exam`, `authorId`, `reviewerId`, `seoTitle`, `metaDescription`, `canonicalUrl`, `noindex`, `heroAssetId`, `faq`, `sources` (`title`, `url`, `publisher`, `accessed`), `pipelineRunId`, `canonVersion`, `qualityReport`.

Rules:

1. The file name equals `<post.slug>.cms.json`.
2. `post.status` is absent. Delivery always lands as a draft.
3. A delivery replaces every field of the CMS row. A field missing from the file is cleared in the CMS. Keep `authorId` (Mark Khoury: `041cfe25-3c0c-4cd4-ba35-5317bbd610f5`) and `heroAssetId` in the file once they exist in the CMS.
4. The only hard CMS rules are a non-empty title and a unique, non-empty slug. Advisory checks never block delivery.

## Stage 5: CMS draft (`scripts/deliver_cms.py`)

Token: `H:/My Drive/Infra/prepsavvy/content-api/CONTENT_API_TOKEN.txt`, or environment variable `CONTENT_API_TOKEN`. Base URL: `PREPSAVVY_BASE_URL`, default `https://prepsavvy.ai`.

```powershell
python scripts/deliver_cms.py --ping
python scripts/deliver_cms.py articles/<slug>.cms.json --check-links
python scripts/deliver_cms.py articles/<slug>.cms.json --apply
```

| Mode | Effect |
|---|---|
| `--ping` | Sends `{"stage": "ping"}` without a post. HTTP 400 `Required` means the token is accepted. Writes nothing. |
| (default) | Dry run. Validates the file, prints slug, body SHA-256, hero, author, source count and links. Sends nothing. |
| `--check-links` | Adds the HTTP status of every link in the body to the dry-run output. |
| `--apply` | Sends the payload. Creates or updates the post by slug as `in_review` and appends a revision. Returns HTTP 201 (created) or 200 (updated) with the advisory checks. |

Server behaviour (`deliverFromPipeline`, `lib/content/service.ts`): a post that is `scheduled` or `published` is never overwritten (HTTP 409); a deleted slug is refused (HTTP 409). The script also refuses a slug whose `studies.json` entry is `published` unless `--allow-published-study` is passed.

Hero images: upload in the admin editor hero slot (`POST /api/admin/content/assets`, admin session; PNG, JPEG, WebP, GIF or AVIF up to 4 MB; alt text required). Copy the resulting asset ID into `post.heroAssetId` in the `.cms.json` file.

Verification after `--apply`:

1. The response status is `in_review`.
2. `https://prepsavvy.ai/admin/blog/<id>` shows the draft; the authenticated preview at `/blog/<slug>` shows the Draft preview banner.
3. The anonymous URL `/blog/<slug>` returns 404.

## Stage 6: edit and publish (`prepsavvy/prepsavvy` admin)

1. Edit in `/admin/blog/<id>`. Every save appends a revision; History restores any revision.
2. Mark publishes or schedules from the editor. No agent publishes or schedules.
3. Edits made in the admin after delivery are the source of truth. Redelivering the `.cms.json` file overwrites them while the post is still a draft.

## Stage 7: release record (`prepsavvy/prepsavvy-blog`)

1. In `studies.json`, set the study `status` to `published` and add `article` with the public URL.
2. Update the README studies table.
3. Run `python scripts/release_manifest.py`, then `python scripts/verify.py`.
4. Commit and push to `main`. CI `Reproduce research release` must pass.

## Current state (2026-12-16)

| Study | Edition | CMS post | CMS status |
|---|---|---|---|
| Philosophy research | 2026-10-23 | `top-philosophy-schools` | published 2026-10-25 |
| Economics research index | 2026-10-27 | `best-economics-schools-in-the-world` | published 2026-11-18 |
| Humanities degree growth | 2026-10-26 | `humanities-degree-growth` (`ad328338-d483-4039-9e90-b29ffea0e543`) | in_review since 2026-10-26 |
| ACT scholarship tiers | 2026-10-26 | `act-scholarship-tiers` (`8c391718-d794-43a1-8841-395da33916f7`) | in_review since 2026-10-26 |
| Philosophy graduate earnings | 2026-10-27 | `philosophy-degree-salary` (`a6fd485a-378d-4e2c-9aa1-3fb9117b43a3`) | in_review since 2026-10-26 |
| Philosophy PhD decision | 2026-10-27 | `philosophy-phd-decision` (`802bc2e3-310a-46c7-baaa-3a2984418314`) | in_review since 2026-10-26 |
| Test-optional scholarships | 2026-10-27 | `test-optional-scholarships` (`56b57f70-5e09-4f45-b8e0-a13b2ac9054a`) | in_review since 2026-10-26 |
| Political science research rankings | No public edition | `political-science-research-rankings` (`469e1f58-8194-484d-8a6a-2acd0d9c31c9`) | in_review since 2026-10-26 |

The five `articles/*.cms.json` bodies equal the CMS bodies byte for byte as of 2026-12-16.
