# Research data inventory for data-driven blog posts, December 2026

This inventory lists research data that PrepSavvy has already sourced and that could support data-driven blog posts on prepsavvy.ai. It records where each asset lives, what it measures, whether a published post already uses it, the search-demand evidence on file and what is missing before an article could be written. Checked 16 December 2026.

## Scope and method

- Sources reviewed: this repository (`studies.json`, `data/`, `articles/`), the private repositories `prepsavvy-intelligence`, `prepsavvy-brand`, `prepsavvy-scrapers`, `prepsavvy-analytics` and `prepsavvy-factory`, the `prepsavvy` application data folder, and BigQuery project `prepsavvy-prod` (datasets `prepsavvy_research` and `search_intel_raw`).
- Published inventory: the live blog index and `https://prepsavvy.ai/sitemap-blog.xml`, fetched 16 December 2026.
- Search demand: Google Keyword Planner snapshots in `prepsavvy-prod.search_intel_raw.gkp_keyword_snapshot`, archived 2026-12-22 to `gs://prepsavvy-prod-bq-archive/2026-12-22/search_intel_raw/gkp_keyword_snapshot/` (restore with `restore.py` there) (166,117 rows, US and India, snapshots 29 September to 7 October 2026). Keyword Planner reports volumes in buckets (50, 500, 5,000, 50,000 a month). The seed set was built around exam, MBA and study-abroad terms, so the absence of a keyword means "not measured", not "no demand". US volumes are cited unless marked otherwise.
- Ranking: evidence readiness (1 to 5) multiplied by search demand and audience fit for GRE/GMAT and graduate-school applicants (1 to 5). Maximum 25.

## Published posts on 16 December 2026

| URL | Data used |
|---|---|
| https://prepsavvy.ai/blog/top-philosophy-schools | Philosophy research index, edition 2026-10-23 (`data/2026-10-23`); explorer at https://prepsavvy.ai/research/philosophy |
| https://prepsavvy.ai/blog/best-economics-schools-in-the-world | Economics research index, edition 2026-10-27 (`data/economics/2026-10-27`); explorer at https://prepsavvy.ai/research/economics |
| https://prepsavvy.ai/blog/why-i-built-prepsavvy | None (founder post) |
| https://prepsavvy.ai/blog/four-gmat-study-tips-from-690-to-760 | None (founder post) |
| https://prepsavvy.ai/blog/how-i-got-760-gmat-while-working-full-time | None (founder post) |
| https://prepsavvy.ai/blog/prepsavvy-new-best-pricing | None (product post) |

No post has been published since 19 November 2026. The five article drafts registered in `studies.json` as `article_draft` (26 to 27 October 2026) remain unpublished.

## Ranked candidates

| Rank | Candidate article | Primary data asset | Evidence (1-5) | Demand and fit (1-5) | Score | Search demand on file (US, monthly bucket) |
|---:|---|---|---:|---:|---:|---|
| 1 | GMAT and GRE scores at the top MBA programs, Class of 2027 | A1 MBA school profiles | 4 | 5 | 20 | "top mba programs" 5,000; "average gmat score" 500; "gmat score for wharton" 500; "best universities for mba" 500; "gre scores for top mba programs" 50 |
| 2 | How many people take the GMAT and GRE: test volumes 2012 to 2025 | A2 GMAC and ETS test-volume tables | 4 | 4 | 16 | "gmat vs gre" 5,000; "gre percentiles" 5,000; "gmat percentile" 500 (IN); test-volume queries not measured |
| 3 | AI models take the GMAT and GRE | A3 LLM exam benchmark | 4 | 4 | 16 | Not measured (no AI-and-exam keywords in the seed set) |
| 4 | GMAT, GRE or no test: what top MBA classes submitted, 2016 to 2025 | A4 MBA test-submission and waiver tables | 3 | 5 | 15 | "gmat vs gre" 5,000; "gmat vs gre for mba" 500; "gre for mba" 500; "mba without gmat" 500; "gmat waiver" 500; "executive assessment" 500 |
| 5 | ACT Scholarships for 2027: Where the Award Tiers Change (draft) | A5 ACT merit conditions | 5 | 2 | 10 | "act scholarship" 500; "scholarships for act scores" 500 |
| 6 | Test-Optional Scholarships: When ACT Scores Still Matter (draft) | A6 Test-optional scholarship routes | 5 | 2 | 10 | "colleges test optional" 5,000 |
| 7 | Philosophy PhD: Time, Funding and What Comes Next (draft) | A7 Survey of Earned Doctorates cells | 5 | 2 | 10 | Not measured; "phd in usa" 500; "gre for phd" 500 |
| 8 | Political science research rankings: influence and growth | A8 Political science department index | 3 | 3 | 9 | "phd in political science in usa" 50 |
| 9 | Where international graduate students go: India outbound flows and F-1 visas | A9 International student flow tables | 3 | 3 | 9 | "f1 visa usa" 5,000; "indian students in usa" 500; "phd for international students in usa" 500 |
| 10 | GMAT prep course prices, 2018 to 2026 | A10 Competitor price history | 3 | 3 | 9 | "top gmat prep programs" 500 |
| 11 | Business master's degree production, 2021 to 2024 | A11 IPEDS completions | 2 | 4 | 8 | "top ms finance programs" 500; "top masters in finance programs" 500; "top business masters programs" 500 |
| 12 | What the GMAT and GRE cost, and how fees changed | A12 Exam fee table | 2 | 4 | 8 | "gre cost" 5,000; "gre price" 5,000; "gmat cost" 500; "gmat price" 500 |
| 13 | Research influence beyond institutional size | A13 Leiden Ranking Open Edition | 3 | 2 | 6 | Not measured |
| 14 | UK humanities departments by REF 2021 research strength | A14 REF 2021 profiles | 3 | 2 | 6 | "uk universities for international students" 500 |
| 15 | Philosophy Degree Salary: What Graduates Earn After College (draft) | A15 College Scorecard philosophy outcomes | 5 | 1 | 5 | Not measured |
| 16 | Humanities Degrees Fell 14%. These Public Universities Grew. (draft) | A16 IPEDS humanities extract | 5 | 1 | 5 | "humanities visa" 50 (no relevant demand measured) |
| 17 | Experimental and cognitive psychology research rankings | A17 Psychology department index | 2 | 2 | 4 | "gre psychology" 500 |
| 18 | Graduate scholarship deadlines and uncovered costs | A18 Graduate funding pilot | 1 | 4 | 4 | "chevening scholarship" 5,000; "study abroad scholarships" 50,000; "daad scholarships" 5,000 |

## Asset register

### A1. MBA school profiles (Class of 2027)

- Location: `C:\Users\mmajd\Projects\prepsavvy\data\schools\*.json` and per-school subfolders (`class-profile.json`, `gmat-score.json`, `employment.json`, `admissions.json`, `deadlines.json`).
- Measures: class size, applications, average, median and range of GMAT (classic and Focus), average GRE, Executive Assessment acceptance, waiver policy, tuition, employment and salary, rankings, with official source URLs.
- Size and coverage: 24 business schools (US, Europe, India, China). Average GMAT is present for 13 schools, median for 9, a range for 14; average GRE for 3 (ISB 325, UCLA 326, Darden 322). Cambridge Judge, IE and INSEAD carry no GMAT figure.
- Date sourced: 15 October 2026. Freshness: current cycle (Class of 2027).
- Used by a post: no. Used by live school pages at https://prepsavvy.ai/schools and `/schools/<slug>/gmat-score`.
- Missing: one comparable metric across schools (averages, medians and ranges are mixed; classic and Focus scales are mixed); Class of 2028 profiles as they publish; a cross-school table and chart; a linking plan to the per-school GMAT pages to avoid duplicating them.

### A2. GMAC and ETS test-volume tables

- Location: `C:\Users\mmajd\Projects\prepsavvy-intelligence\psbi\data\macro\` files `gmat_exams_by_testing_year.csv`, `gmat_exams_by_citizenship.csv`, `gre_exams_by_testing_year.csv`, `gre_intended_field.csv`, `executive_assessment.csv`, `lsat_administrations.csv`, `mcat_examinees.csv`, with source rows in `sources_gmat.csv` and `sources_gre_ets_ats.csv`. Google Trends interest for the same exams: `prepsavvy-prod.search_intel_raw.trends_series` (62,882 rows, monthly 2019 to September 2026) and `search-intel/trends-series.json`.
- Measures: global GMAT exams by testing year with citizenship splits and mean total score for 13 countries; GRE examinees by testing year with citizenship splits; GRE intended graduate field (business, engineering, life sciences only).
- Size and coverage: GMAT TY2012 to TY2025 (13 years; global exams fell from 286,529 to 93,196); GRE 2014-15 to 2024-25 (11 years; global examinees fell from 576,209 to 206,004); GMAT by citizenship 123 rows.
- Date sourced: 18 September 2026 (GMAC and ETS publications). Freshness: latest testing years available at collection.
- Used by a post: no.
- Missing: confirmation that TY2025 GMAT and 2024-25 GRE figures are final published values; treatment of the GMAT Focus transition (TY2024 onward) and the GRE shortened test (September 2023); intended-field coverage for more than three fields; charts.

### A3. LLM exam benchmark (AI models take the GMAT and GRE)

- Location: `C:\Users\mmajd\Projects\prepsavvy-brand\data\gmat-benchmark.json`, `gre-benchmark.json`, `act-benchmark.json`, method in `data\README.md`, run-level rescoring in `data\legacy-rescore\`. Rendered social graphics in `C:\Users\mmajd\Projects\prepsavvy-brand\out\` (`anthropic-models.png`, `anthropic-years.png`, `openai-time.png`, `openai-years.png`).
- Measures: scaled scores of language models on full-length PrepSavvy GMAT Focus (64 questions), GRE (54 questions) and ACT (171 questions) exams, with section scores, cost, tokens, time, standard errors, exclusions and per-model caveats; GMAC and ETS human reference points.
- Size and coverage: GMAT 66 models, 229 valid runs (212 clean); GRE 45 models, 155 valid runs (23 clean); ACT 37 models, 114 valid runs. Highest GMAT means: Claude Opus 5 and Gemini 3.5 Flash 778.3, Claude Sonnet 5 771.7, Claude Opus 5.5 770, o3 765.
- Date sourced: runs September to October 2026; dataset rebuilt 17 October 2026. Freshness: two months; models released since then are absent.
- Used by a post: no blog use. Social graphics were rendered; their publication status was not verified for this inventory.
- Missing: founder confirmation that the data is final; disclosure of the method limits (random forms rather than a common form; the answer-first protocol understates 21 of 66 GMAT models; only 23 clean GRE runs); a refresh with current models; a public reproduction edition in this repository if the post cites reproducibility.

### A4. MBA test-submission, waiver and policy tables

- Location: `C:\Users\mmajd\Projects\prepsavvy-intelligence\psbi\data\macro\` files `mba_class_profile_test_submission.csv`, `mba_waiver_share_named_schools.csv`, `mba_test_policy_counts.csv`, `ats_test_policy.csv`, `ats_applications_by_program.csv`, `ats_international.csv`, `mba_format_enrollment.csv`, `online_mba_enrollment.csv`, `mim_specialized_masters.csv`, `deferred_enrollment.csv`.
- Measures: share of each entering MBA class submitting GMAT, GRE, Executive Assessment or no score; share admitted without a test; counts of programs that are test-optional or accept the GRE; GMAC Application Trends Survey results by program type and region.
- Size and coverage: 31 US MBA programs by 10 entering years (2016 to 2025, 310 rows; GRE share numeric in 261 rows, GMAT share in 124, average or median GMAT in 36); waiver shares for 32 schools (2020 to 2026); Application Trends Survey 2016 to 2025 (280 rows).
- Date sourced: 18 September 2026 (school class profiles, Poets&Quants, Clear Admit, GMAC). Freshness: entering class 2025 is the latest; Class of 2027 profiles (entering 2025) are partly captured.
- Used by a post: no. The live guide https://prepsavvy.ai/exams/gmat/waivers covers waiver policy for ten programs without the time series.
- Missing: verification of secondary-source cells against school releases; handling of "not published" cells; a GMAT Focus versus classic split for 2024 and 2025; entering-class 2026 data as it publishes.

### A5. ACT merit scholarship conditions (draft article)

- Location: `data/act-scholarships/2026-10-26/` (`merit.json`, `merit.csv`), `articles/act-scholarship-tiers.md`, `scripts/merit_scholarships.py`. Warehouse source `scholarship_merit_pilot` in `prepsavvy-prod.prepsavvy_research.records`.
- Measures: 47 fall-2027 qualification conditions at Alabama, UAB and North Alabama, with ACT/SAT routes, GPA, residency, renewal and timing.
- Date sourced: 26 October 2026. Freshness: weekly refresh, last run 14 December 2026.
- Used by a post: no. Article draft complete with chart; status `article_draft`.
- Missing: editorial approval and publication; a check that the frozen conditions still match the 14 December refresh.

### A6. Test-optional scholarship routes (draft article)

- Location: `data/test-optional-scholarships/2026-10-27/`, `articles/test-optional-scholarships.md`, `scripts/test_optional_scholarships.py`. Warehouse source `scholarship_merit_expansion_2027`.
- Measures: 16 alternative eligibility routes across nine award tiers at the University of Kentucky (nonresident) and Eastern Kentucky University, fall 2027.
- Date sourced: 26 to 27 October 2026. Freshness: weekly refresh, last run 14 December 2026.
- Used by a post: no. Article draft complete with two charts.
- Missing: editorial approval and publication.

### A7. Survey of Earned Doctorates, philosophy context (draft article)

- Location: `data/philosophy-doctorates/2026-10-27/` (`cells.csv`, `definitions.json`), `articles/philosophy-phd-decision.md`, `scripts/doctorate_decision.py`. Warehouse source `sed2025_philosophy_context`.
- Measures: 453 official cells on doctorate awards, time to degree, funding, debt and post-graduation plans for philosophy, philosophy and religious studies, and humanities.
- Date sourced: 26 October 2026 (NSF SED 2025 release). Freshness: monthly verification, last run 2 December 2026, unchanged.
- Used by a post: no. Article draft complete with two charts.
- Missing: editorial approval and publication. GRE relevance is indirect; the draft does not reference graduate admissions testing.

### A8. Political science department research index

- Location: private pipeline `C:\Users\mmajd\Projects\prepsavvy-intelligence\research\` (`department-studies/political-science*.json`, `docs/research/2026-10-27-political-science-r8.md`); warehouse sources `department_political_science_*` in `prepsavvy_research.records`.
- Measures: research influence and journal-adjusted publication growth by institution in leading political science and international relations journals.
- Size and coverage: 5,749 papers, 44 qualifying institutions (revision r8).
- Date sourced: 26 to 27 October 2026. Freshness: OpenAlex citation counts as of acquisition.
- Used by a post: no. A review draft exists in the CMS; the economics series article it parallels is published.
- Missing: a public reproducible edition in this repository; resolution of one withheld affiliation; editorial approval.

### A9. International student flow tables

- Location: `C:\Users\mmajd\Projects\prepsavvy-intelligence\psbi\data\macro\` files `india_students_by_destination.csv`, `india_students_abroad_total.csv`, `india_outbound_flows_notes.csv`, `f1_visa_issuances.csv`, `h1b_lottery.csv`, `destination_policy_shifts.csv`, `us_policy_timeline.csv`, source rows in `sources_india_visa.csv`.
- Measures: Indian students abroad by destination country; US F-1 issuances by period; H-1B registrations and selections; dated destination policy changes.
- Size and coverage: 122 destination rows (2014-15 to year ending June 2025); 21 F-1 rows (through calendar 2025); 7 H-1B fiscal years.
- Date sourced: 18 September 2026. Freshness: latest official releases at collection; F-1 data moves monthly.
- Used by a post: no.
- Missing: a refresh of F-1 and destination figures; a GRE or GMAT link in the narrative (ETS and GMAC citizenship splits in A2 supply it); charts.

### A10. Competitor price history

- Location: `C:\Users\mmajd\Projects\prepsavvy-intelligence\psbi\data\competitors\pricing_history.csv` (with `competitors.csv`, `positioning.csv`).
- Measures: list prices of GMAT and GRE prep plans by brand and date, from live pages and Wayback Machine captures.
- Size and coverage: 211 price rows, 30 brands, January 2018 to September 2026.
- Date sourced: 18 September 2026. Freshness: three months.
- Used by a post: no. Related live pages: https://prepsavvy.ai/compare and the pricing post.
- Missing: a refresh; a rule for comparing plans of different lengths and scope; a decision on naming competitors in a research post.

### A11. IPEDS completions (full extract)

- Location: `prepsavvy-prod.prepsavvy_research.ipeds_degrees` and `ipeds_institutions` (views over `records`, source `ipeds`, 294,690 rows); query library in `prepsavvy-intelligence\research\queries\`.
- Measures: first-major awards by institution, CIP subject and award level, 2021 and 2024.
- Size and coverage: all US Title IV institutions. Business (CIP 52) master's awards: 204,956 at 1,317 institutions in 2021 and 201,792 at 1,324 institutions in 2024.
- Date sourced: 22 October 2026 (IPEDS C2021_A, C2024_A). Freshness: 2024 is the latest verified completions year.
- Used by a post: the humanities draft (A16) and the published philosophy article use subsets.
- Missing: a defined program scope (MBA, finance, accounting, business analytics), institution-level analysis and charts.

### A12. Exam fee table

- Location: `C:\Users\mmajd\Projects\prepsavvy-intelligence\psbi\data\macro\exam_fees.csv`; testing-organization financials in `testing_org_financials.csv`, `ets_financials.csv`, `gmac_financials.csv`.
- Measures: GMAT, GRE and Executive Assessment fees by region and date; ETS and GMAC revenue from public filings.
- Size and coverage: 10 fee rows, several marked "not published in this pass"; 32 financial rows.
- Date sourced: 18 September 2026.
- Used by a post: no. The live exam pages under https://prepsavvy.ai/exams carry current fees.
- Missing: a complete fee history by year and region; a decision on overlap with the exam fee pages.

### A13. Leiden Ranking Open Edition

- Location: `prepsavvy-prod.prepsavvy_research.leiden_impact` (source `leiden`, 33,937 rows); outline in `prepsavvy-intelligence\docs\research\03-research-influence.md`.
- Measures: university share of top-decile cited publications by broad field, windows 2015-2018 and 2020-2023.
- Date sourced: 22 October 2026 (Leiden 2025 edition). Freshness: current edition.
- Used by a post: no.
- Missing: field-level scope for graduate applicants; stability intervals in the published comparison; article draft and charts.

### A14. REF 2021 profiles

- Location: `prepsavvy-prod.prepsavvy_research.ref_profiles` (source `ref2021`, 7,552 profiles); outline in `prepsavvy-intelligence\docs\research\04-humanities-strength.md`.
- Measures: UK research assessment quality profiles by institution and unit of assessment.
- Date sourced: 22 October 2026; reverified 2 December 2026. Freshness: REF 2021 is the latest exercise.
- Used by a post: no.
- Missing: subject scope beyond humanities; article draft and charts.

### A15. College Scorecard philosophy outcomes (draft article)

- Location: `data/philosophy-outcomes/2026-10-27/`, `articles/philosophy-degree-salary.md`, `scripts/philosophy_outcomes.py`. Warehouse source `fieldstudy_philosophy_bachelor_outcomes`.
- Measures: earnings and borrowing of philosophy bachelor's graduates, national benchmark and six University of California campuses, from 802 program groups.
- Date sourced: 26 October 2026 (Scorecard release of 15 October 2026). Freshness: monthly refresh, last run 1 December 2026, unchanged.
- Used by a post: no. Article draft complete with two charts.
- Missing: editorial approval and publication. Audience is undergraduates choosing a major.

### A16. IPEDS humanities extract (draft article)

- Location: `data/humanities-growth/2026-10-26/`, `articles/humanities-degree-growth.md`, `scripts/humanities_growth.py`.
- Measures: 21,954 award records; selected humanities bachelor's awards fell from 87,916 (2021) to 75,626 (2024), 14.0%.
- Date sourced: 22 to 26 October 2026. Freshness: 2024 is the latest verified year.
- Used by a post: no. Article draft complete with three charts.
- Missing: editorial approval and publication. Audience is undergraduates and local news.

### A17. Experimental and cognitive psychology department index

- Location: `prepsavvy-intelligence\research\department-studies\experimental-cognitive-psychology.json`; warehouse sources `department_experimental_cognitive_psychology_*`.
- Measures: research influence by institution in candidate psychology journals.
- Size and coverage: 94 institutions computed; 10,103 journal records.
- Date sourced: 26 October 2026.
- Used by a post: no.
- Missing: journal-panel review, publisher-date and affiliation checks of the kind applied to economics and political science; a public edition; a draft.

### A18. Graduate funding pilot

- Location: `prepsavvy-intelligence\research\funding\`, `docs\research\01-scholarship-conditions.md`; warehouse source `scholarships` (3 records).
- Measures: deadlines and coverage rules for Stanford Knight-Hennessy, Chevening (MBA cap) and Oxford Clarendon.
- Date sourced: 22 October 2026. Freshness: weekly refresh, last run 14 December 2026.
- Used by a post: no.
- Missing: coverage; three awards do not support an article. Skoll and AfOx acquisition is disabled after HTTP 403 responses.

## Assets with no stand-alone candidate

| Asset | Location | Status |
|---|---|---|
| Philosophy correction candidate (83 source-backed changes, 23,385 works) and combined identity candidate (24,618 works, 119 institutions) | `prepsavvy-intelligence\docs\research\2026-10-26-philosophy-reconciliation-candidate.md`, `2026-10-27-philosophy-combined-identity-candidate.md` | Supports a correction to the published philosophy article and explorer, not a new post |
| Economics institutional-news scenario (Chicago and Berkeley each gain one paper; ranks unchanged) | `prepsavvy-intelligence\docs\research\2026-10-27-economics-institutional-news-scenario.md` | Supports a correction to the published economics article |
| OpenAlex economics field counts, 2020 to 2023 | `prepsavvy_research` source `openalex` | Superseded by the published economics index |
| Certifications, law and medical admissions tables (`certifications_by_year.csv`, `law_school_applicants.csv`, `amcas_applicants.csv`) | `prepsavvy-intelligence\psbi\data\macro\` | Outside the GRE/GMAT audience |
| GMAT Club and app-store review corpus (358 GMAT Club reviews, 4,039 app reviews, 3,484 coded rows) | `prepsavvy-intelligence\psbi\data\voc\` | Competitor reviews; collected for positioning research |
| Test-center venue directory | `prepsavvy-scrapers`, Neon `test_centers` tables | Directory pages were retired; not proposed |
