# PrepSavvy research and open data

Research data and reproducible figures supporting the [PrepSavvy blog](https://prepsavvy.ai/blog).

The [pipeline runbook](PIPELINE.md) documents each stage from source collection to a published post.

## Studies

| Study | Evidence | Editorial status |
|---|---|---|
| [Philosophy research](https://prepsavvy.ai/blog/top-philosophy-schools) | 23,457 articles, 31 journals, 112 ranked institutions; [explore the data](https://prepsavvy.ai/research/philosophy) | Published |
| [Economics research index](data/economics/2026-10-27) | 7,036 papers in eight leading economics journals, 2015 to 2024; 56 universities ranked by share of the most-cited papers; standalone calculator | Published: [article](https://prepsavvy.ai/blog/best-economics-schools-in-the-world) |
| [Humanities degree growth](data/humanities-growth/2026-10-26) | 21,954 federal award records; national, institution and subject comparisons; three original charts | Article draft, evidence available |
| [ACT scholarship tiers](data/act-scholarships/2026-10-26) | 47 qualification conditions at three Alabama public universities for fall 2027; official sources and a cash-tier chart | Article draft, evidence available |
| [Philosophy graduate earnings](data/philosophy-outcomes/2026-10-27) | Official federal earnings and borrowing data; national benchmark and six UC comparisons with cohort counts; two original charts | Article draft, evidence available |
| [The philosophy PhD decision](data/philosophy-doctorates/2026-10-27) | 453 official source cells on awards, time, funding, debt and graduation plans; separate field scopes and two original charts | Article draft, evidence available |
| [Test-optional scholarship decisions](data/test-optional-scholarships/2026-10-27) | 16 alternative eligibility routes across nine UKY/EKU award tiers; two original charts show when a score changes the tier and when GPA already qualifies | Article draft, evidence available |

The [study registry](studies.json) distinguishes published articles from draft research. The humanities edition includes its [article draft](articles/humanities-degree-growth.md), [sources](articles/humanities-degree-growth.sources.json), [calculation code](scripts/humanities_growth.py) and [chart code](scripts/humanities_graphs.py). Run the commands in its [reproduction guide](data/humanities-growth/2026-10-26/README.md) without an API key or warehouse account.

Department studies still undergoing source validation remain in the private research pipeline. Collection completeness alone does not establish that institutional affiliations or journal publication dates are correct.

The ACT scholarship edition includes its [article draft](articles/act-scholarship-tiers.md), [sources](articles/act-scholarship-tiers.sources.json), [frozen award conditions](data/act-scholarships/2026-10-26/merit.json) and [offline chart calculator](scripts/merit_scholarships.py). The 47 conditions include alternative ACT and SAT routes, not 47 distinct scholarships. The [reproduction guide](data/act-scholarships/2026-10-26/README.md) documents score, GPA, residency, citizenship, renewal and timing differences.

The philosophy outcomes edition includes its [article draft](articles/philosophy-degree-salary.md), [source notes](articles/philosophy-degree-salary.sources.json), [frozen program records](data/philosophy-outcomes/2026-10-27/programs.json) and [offline calculator](scripts/philosophy_outcomes.py). Its [reproduction guide](data/philosophy-outcomes/2026-10-27/README.md) preserves the different earnings and borrowing cohorts, campus pooling and suppression. The 27 October edition label is the planned editorial edition; all original source acquisition occurred on 26 October. The study does not estimate the causal earnings effect of a university or a matched-cohort return on investment.

The doctorate edition includes its [article draft](articles/philosophy-phd-decision.md), [source notes](articles/philosophy-phd-decision.sources.json), [source-native cells](data/philosophy-doctorates/2026-10-27/cells.csv) and [offline calculator](scripts/doctorate_decision.py). Its [reproduction guide](data/philosophy-doctorates/2026-10-27/README.md) preserves the distinction between detailed Philosophy awards, combined Philosophy and religious studies profiles, and Humanities-wide funding/debt. The census describes doctorate recipients, not entrants or completion probabilities. Original sources were acquired on 26 October for the planned 27 October edition.

The test-optional edition includes its [article draft](articles/test-optional-scholarships.md), [official sources](articles/test-optional-scholarships.sources.json), [frozen qualification routes](data/test-optional-scholarships/2026-10-27/merit.json) and [offline calculator](scripts/test_optional_scholarships.py). It separately covers Kentucky's nonresident Bluegrass awards and Eastern Kentucky's ordinary in-state freshman awards for fall 2027. Alternative routes are not added together, and published thresholds do not guarantee an award. [Reproduction and eligibility notes](data/test-optional-scholarships/2026-10-27/README.md) retain GPA, residency, test, funding, duration and renewal conditions. The original three-school Alabama edition is unchanged.

## Philosophy research index, 23 October 2026

**Published article:** [Top Philosophy Schools Worldwide for Research and Influence](https://prepsavvy.ai/blog/top-philosophy-schools). This repository contains the source data, calculation methods and code needed to reproduce the research in full. The [article source](articles/top-philosophy-schools.md) includes a direct link back to this reproduction repository.

The release contains 23,457 indexed articles in 31 selected philosophy journals, a research index of 112 institutions with at least 50 articles, and U.S. philosophy-family degree awards for 2018–2024. Research measures institutional affiliations at publication. It does not measure the complete output of current department faculty or all books and languages.

| File | Contents |
|---|---|
| [schools.csv](data/2026-10-23/schools.csv) | All ranked institutions, influence, citations, publication growth and matched U.S. degree counts |
| [works.jsonl](data/2026-10-23/works.jsonl) | Frozen article identifiers, citations, journals and curated institutional affiliations |
| [program-years.csv](data/2026-10-23/program-years.csv) | Annual institution and award-level degree totals |
| [program-details.csv](data/2026-10-23/program-details.csv) | Constituent subject codes and reporting flags |
| [journals.json](data/2026-10-23/journals.json) | Explicit journal names and ISSNs |
| [affiliation-audit.json](data/2026-10-23/affiliation-audit.json) | Reviewed affiliation anomalies and retained credits |
| [manifest.json](data/2026-10-23/manifest.json) | Source URLs, collection times and data/code SHA-256 checksums |
| [sensitivity.json](data/2026-10-23/sensitivity.json) | Rankings after excluding technology journals or Synthese |

Download the [data and calculator ZIP](data/2026-10-23/philosophy-evidence.zip), or clone the repository to reproduce the figures too.

The [image shortlist](articles/philosophy-image-shortlist.md) provides reviewed hero and supporting-image options with creators, source pages, captions and reuse terms.

## Reproduce

Python 3.11 or newer is recommended. The calculation and integrity verification use the standard library. No credentials, API key or warehouse account are required.

```sh
python scripts/verify.py
python -m pip install -r requirements.txt
python scripts/graphs.py
python scripts/editorial_analysis.py
python scripts/graphs_v3.py
python scripts/profiles.py
```

The verifier checks every file listed in the source manifest, independently recalculates all 112 school rows, compares numeric values with tolerance 1e-8 and checks the sensitivity results. The graph script writes four figures as both PNG and SVG to `figures/2026-10-23/`. Matplotlib is pinned to 3.10.8; fonts use the bundled, OFL-licensed Manrope family with PrepSavvy’s canonical royal blue.

1. **Research influence:** the top ten by highly cited research contribution.
2. **Research momentum:** all top-twenty institutions, with publication counts in both five-year periods.
3. **Citation concentration:** highly cited share among institutions with at least 100 articles, with Oxford as a comparison.
4. **Influence and growth:** all 112 institutions on a single scatter plot.

The current article uses three revised charts generated by `graphs_v3.py`: influence, highly cited share and publication growth. Bars use brand blue with country flags; growth is green and decline is blue. Every revised chart carries the canonical PrepSavvy wordmark. NYU's journal comparison is retained as supplementary research and is excluded from the article. The original charts remain available for earlier editions.

The article closes with its applicant conclusion. Numbered superscript references link to the CMS source list; the corresponding source metadata is preserved in [top-philosophy-schools.sources.json](articles/top-philosophy-schools.sources.json). Methodology is linked through the research footnote and documented below. Flag assets and their provenance are bundled in [assets/flags](assets/flags/README.md).

The [NYU venue comparison](analysis/2026-10-23/nyu-journals.csv) is derived directly from the frozen article records by `editorial_analysis.py`. Philosophical Studies accounts for 17 of the net 18 fewer NYU-affiliated articles. The [university profiles](profiles/philosophy-universities.json) combine the original research measures with official department sources. Generate the application's serving copy with `python scripts/profiles.py --output ../prepsavvy/public/research/philosophy/universities.json`.

Style tokens and their references are in `assets/chart-style.json`. The bundled font license is in `assets/fonts/OFL.txt`. The original release is preserved at tag `philosophy-2026-10-23`; this editorial revision changes presentation and interpretation, not the frozen ranking data.

## Method and sources

Articles cover publication years 2015–2024. Citations are those indexed at collection on 23 October 2026. The influence score uses citation deciles within each journal and year; boundary ties receive fractional credit, and institutional credit is split equally across eligible education institutions. At least 50 articles are required; fractional citations break score ties. Self-citations are included. Flagged acknowledgment-like affiliation strings receive the documented review rules before institution attribution.

U.S. awards are NCES IPEDS first-major awards in detailed CIP codes within family 38.01, including philosophy, logic, ethics and related philosophy programs. Religion, clinical bioethics and joint degrees classified elsewhere are excluded. Research doctorates use award level 17. Three-year averages require all three reported years. Missing values are blank, not zero. The explicit [crosswalk](data/2026-10-23/crosswalk.json) documents campus aggregation. Rutgers bachelor's awards combine three campuses; doctorates are New Brunswick. Washington degree counts are Seattle only.

Primary sources: [OpenAlex](https://openalex.org/), [NCES IPEDS](https://nces.ed.gov/ipeds/use-the-data). Exact download/API URLs and collection hashes are in the manifest. The OpenAlex extract omits individual author identities and credentialed request parameters. The frozen, curated fields are sufficient to reproduce every published calculation; this is not a complete mirror of the upstream APIs.

## Citation and reuse

Suggested citation: PrepSavvy (2026). *Top Philosophy Schools Worldwide for Research and Influence*. Data edition 2026-10-23. https://prepsavvy.ai/blog/top-philosophy-schools. Supporting data and code: https://github.com/prepsavvy/prepsavvy-blog.

OpenAlex metadata are CC0. NCES federal data retain their source attribution. PrepSavvy's original compilation, prose and figures are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original reproduction code is offered under the [MIT license](LICENSE). These terms do not relicense third-party material. No academic peer review is claimed by this draft release.
