**NJIT IS373 · Reviews 1–3 · Combined individual project record**

**December 3 follow-up:** [Targeted improvements and current limitations](#review-3-targeted-improvements).
PR #10 is merged. New retrieval/portfolio fixes are tested locally and await release;
production still serves the older three-passage, extractive version.

**Review 3 — checked December 2, 2026 Eastern (December 3 UTC):**
[Portfolio release checks](#portfolio-release) · [RAG release checks](#rag-release).
Actual checks below are AI-performed at the owner’s request, not student observations
or human peer feedback. Release verification is partial: paid generation, production
restart, current deployed SHA and independent individual-project feedback remain unverified.
The Research/Build records below are retained as dated history.

**Build update — 2026-11-17:** [Live portfolio](https://amman-app.134-209-120-185.sslip.io/portfolio) and [live knowledge assistant](https://amman-app.134-209-120-185.sslip.io/assistant) return trusted HTTPS responses. The assistant uses real vector retrieval and explicitly extractive answers. **LLM generation integration is implemented but paid activation and real-provider evaluation remain pending.** See [portfolio Build](#portfolio-build) and [technical Build](#rag-build); the Review 1 research below is retained as historical Plan evidence. Review 2 deadline supplied by owner: November 24, 2026, 1 PM Eastern.

Prepared 2026-11-16. Submission deadline supplied in the assignment request:
2026-11-17, 1 PM Eastern; Canvas remains the authority. This is one evolving
individual record, separate from any shared group record.

**Status and authorship:** Research and this plan were drafted with AI assistance
at the owner's request. Source observations and local checks below were performed
by AI; they are not claims of independent student research, peer feedback, or
personal reflection. Decisions are provisional proposals made under the request
to complete Plan using reasonable choices. Existing learner explanations in
[LEARNING](../../LEARNING.md) remain unchanged. Earlier conversations are available
only through the existing repository records. Private career reflection is excluded.

**Review 1 research-review index (historical status)**

| Requirement | Evidence | Status on 2026-11-16 |
|---|---|---|
| Portfolio research | [Three employers](#employer-postings), [career comparison](#career-comparison) | Original pages observed; fit is provisional |
| Portfolio design | [Reader, evidence map and layouts](#portfolio-design) | Planned |
| Portfolio review | [Peer question and next steps](#portfolio-next) | Human feedback pending |
| Technical research | [Primary sources](#technical-sources), [alternatives](#technical-comparisons) | Sources observed; experiment planned |
| RAG design | [Architecture](#architecture), [five stories](#observable-stories) | Planned |
| Corpus and trace | [Permission manifest](#source-manifest), [sample trace](#proposed-trace) | Pages observed; import/retrieval/generation not run |
| Evaluation | [Five questions](#evaluation-plan) | Expected results only |
| Hosting | [Resource plan](#hosting-and-resources) | Local server records inspected; current hosted state unverified |
| Verification | [Actual checks](#actual-checks) | Observed locally on existing APP-003 code |

Course sources, accessed 2026-11-16:
[portfolio brief](https://kaw393939.github.io/is373-studio/projects/portfolio.html),
[RAG brief](https://kaw393939.github.io/is373-studio/projects/individual.html), and
[research-review index/template](https://kaw393939.github.io/is373-studio/templates/project-record.html#research-review-index).
The published template includes “Individual” in both project headings; this record
uses the two exact headings explicitly requested for this submission. Both identify
individual work. Confirm the wording against Canvas before submitting.

<a id="1-portfolio--career-research"></a>
## 1. Portfolio + career research

<a id="review-3-targeted-improvements"></a>
### Review 3 follow-up — targeted improvements, December 3, 2026

Owner requested safe fixes after submitting Canvas. Work starts from merged main
`b5caab9e31ea9538e9463e7d21362121184b870e`, branch
`codex/review-3-targeted-fixes`. [Follow-up PR #11](https://github.com/Singh01113/my-app-studio/pull/11), implementation/evidence commit `10184cbe3ca2d4525c6b7f8dd5792a75e7364c9d`. [Exact current PR checks](https://github.com/Singh01113/my-app-studio/pull/11/checks). All checks here are AI-executed, not peer feedback.
The earlier Review 1/2/3 evidence files are preserved unchanged.

| Area | Implemented / tested locally now | Verified hosted now / remaining |
|---|---|---|
| Retrieval | Four evidence passages instead of three; same real MiniLM model, scores, thresholds, source IDs and database schema | Hosted still returns three; deployment pending |
| Generation | Four-passage citation/input contract tested with offline provider fixtures; existing exact-quote validation, 12 KB input limit, 1,200 output tokens, 20 attempts/day, timeouts and fallback preserved | Disabled; no actual generated answer or paid request. No local API key; hosted key presence not inspected. No approved endpoint established |
| Portfolio | Current group MVP/database contribution and PR #6; current-main evidence links; employer research explicitly historical | Both apps load, but hosted portfolio still says Plan stage / generation not connected and links to old Build branch |
| Permissions / ShiftBoard | Full account/role/import regressions, CSRF and same-session demotion pass using isolated accounts; browser signup/login/logout retained | Anonymous identity/admin APIs 401; protected pages redirect to login. No hosted account creation/admin import or role mutation |
| Data | Real-model import 26 chunks, repeat zero, five versions; fresh-process and full isolated application restart preserve sources and answer | Five sources / 26 passages observed. No production import/restart/data change |
| Browser / links | Skip-link keyboard activation, all four section links, contact destination; both pages at 1440, 390, 320 px without overflow; desktop/mobile portfolio screenshots inspected | Same navigation and width checks executed on hosted pages; all five source originals and public portfolio destinations HTTP 200 |
| Version / setup | Dependencies, model hash checks and manual deployment instructions retained; evaluation command below added | Health has no deployed SHA. Historical deployed SHA is not independently confirmed now. Merge/CI does not deploy |

**Before/after retrieval, same local corpus:** [complete passages, scores, IDs and URLs](../evidence/review3-followup/retrieval.json).
This is a bounded recall improvement, not a new ranker or a general accuracy score.
The previously missed evidence ranked fourth. Increasing the window also returns
more redundant material and may increase provider input usage if later authorized;
all hard input/output and attempt caps remain unchanged. No answer-specific rule,
query rewrite, source edit, re-embedding or production reimport is required.

| Question | Original top 3 | New top 4 / inspected support |
|---|---|---|
| Q1 MFA definition | Definition and barrier available | Definition retained; C02 terminology added |
| Q2 urgent email | Delete / Recognize / Resist; no independent contact guidance | Adds C03 `:004`: obtain contact details from a verified website or contact the person another way |
| Q3 password theft / phishable MFA | Barrier, definition, later resistant-authentication chunk; missing explicit vulnerability | Adds C05 `:003`: OTP/SMS susceptibility and phishing-resistant alternatives; both requested aspects now present |
| Q4 account/device actions | Password and software-update evidence | Retains these; fourth passage is additional MFA context, not a synthesized two-action answer |
| Q5 fabricated CVE | Guarded abstention | Same abstention; zero evidence/provider calls |

Additional diagnostic questions covered independent verification, SMS versus security
keys, blanket MFA protection and password reuse. Their relevant evidence is present;
the cooking question abstains. These questions were selected after corpus inspection,
not a blinded evaluation. SMS comparison still returns some irrelevant phishing
background. Extractive responses quote whole passages; `supported=true` is a
retrieval gate, not proof that every passage answers every clause. Real LLM semantic
claim validation remains untested. Historical Review 2 statements that Q2/Q3 were
fully covered are not a guarantee for current queries/platforms; the later missing
passages and this exact before/after trace supersede those broad claims.

Reproduce without provider calls or changes to an existing database:

```sh
.venv/bin/python scripts/evaluate_release.py --snapshots runtime/review2-sources --output /tmp/release-retrieval.json
```

Snapshots are retained public agency HTML outside Git; prepare them using the existing
[import/setup instructions](../../deploy/README.md). Different fetched source revisions
may yield different results; compare content hashes recorded in the evidence.

**Actual checks and evidence:**

- `python3 studio.py check`: Black/Pylint and **153 passed** (132 regressions,
  18 cumulative contracts, 3 Chromium journeys). [Final log](../evidence/review3-followup/local-checks.txt).
  The existing Starlette/httpx deprecation warning remains; no tests skipped.
- New evaluator separately passed Black and `PYTHONPATH=. .venv/bin/pylint scripts/evaluate_release.py`.
  Initial direct script lint failed on import path/comment placement; corrected and rerun.
- [Isolated repeat/new-process evidence](../evidence/review3-followup/isolated-persistence.json)
  and [two separate Uvicorn processes](../evidence/review3-followup/app-restart.json).
- [Hosted five-query traces](../evidence/review3-followup/hosted-queries.json): five HTTP 200,
  Q1–Q4 extractive, Q5 abstains; current hosted Q2/Q3 limitations remain.
- [Public HTTP/citation checks](../evidence/review3-followup/hosted-http.json) and
  [fresh local/hosted browser checks](../evidence/review3-followup/browser.json).
  Initial sandbox network request failed DNS; authorized network rerun succeeded.
- New PR Linux/Windows CI must be inspected on its exact pushed head. Local success
  is not substituted for CI; the PR checks tab records that independent result.

**Group case study correction:** With explicit owner permission, signed-in inspection
of [current group record](https://github.com/kushalpatel71/is373-group-content-system/blob/main/docs/group-plan.md#verified-main-release-and-final-submission-links)
and [PR #6](https://github.com/kushalpatel71/is373-group-content-system/pull/6)
verified accepted Amman-authored database/revision/snapshot/integrity contributions,
AI assistance, and deferred experimental retrieval. The group record identifies
accepted commits `2367b5c` and `31d8327`, hosted code `74b4a81` and public guide #8.
The public group app, health and guide API returned 200 now. Group historical test
counts were inspected, not rerun here. PR #6 currently displays merged into its
integration branch; the record's earlier closed-not-merged paragraph is historical.
No private repository content or credentials are copied into this evidence folder.
Instructor access to the private links remains unconfirmed.

**Next / incomplete:** No deployment was performed. The owner explicitly prohibits
production restarts without authorization; applying this release requires approval
for a scoped app image update/recreation, preserving `deploy/data` and all other
services. Follow the [existing deployment runbook](../../deploy/README.md), keep the
previous image for rollback, record the deployed source SHA, and rerun hosted Q1–Q5
and portfolio checks. No proxy, domain or deployment-pipeline change is needed.

Actual LLM generation requires a privately configured OpenAI API project key with
Responses access, model access/billing and explicit spending approval. Keep
`RAG_GENERATION_ENABLED=0` until approved; configure `OPENAI_API_KEY` and
`RAG_GENERATION_MODEL=gpt-5.6-luna` privately as documented. No key should be sent
in chat. Official [model](https://developers.openai.com/api/docs/models/gpt-5.6-luna)
and [Responses](https://developers.openai.com/api/reference/resources/responses/methods/create)
documentation were reopened December 3 using the OpenAI Docs skill. Account access
cannot be inferred from the documentation or a ChatGPT subscription. After separate
approval, execute the opt-in hosted evaluation and manually inspect every claim and
citation before marking generation complete. Peer feedback remains pending.

**Canvas correction:** Add a dated update stating PR #10 merged, local retrieval
coverage and portfolio improvements are verified, but deployment and real LLM
verification remain pending. Do not label these improvements as hosted yet, and do
not replace the submission with a claim of complete RAG generation.

<a id="portfolio-release"></a>
### Review 3 — Checked Release

Checked **December 2, 2026 Eastern / December 3 UTC**, starting from main
`6a0a3f38da044feff96e0c39a48de65933cd0c61`, on `codex/review-3-checked-release`.
[Live portfolio](https://amman-app.134-209-120-185.sslip.io/portfolio) ·
[Repository](https://github.com/Singh01113/my-app-studio) ·
[Career research](#employer-postings) · [Retained case-study descriptions](#portfolio-build).

The existing single-page cards describe ShiftBoard, the assistant, Server Studio and
the group Plan; there are no separate case-study routes. The introduction names
Amman and a backend/software-engineering direction. Research still informs the
emphasis on review, CI and evidence. This check does not revalidate job vacancies
or independently establish every self-reported skill/contribution.

| Steps / expected result | Actual result | Status / evidence |
|---|---|---|
| Open HTTPS portfolio; expect introduction and target role | 200; introduction and four project cards rendered in Codex Chromium at 1280×720 | Pass; [HTTP checks](../evidence/review3/hosted-http.json) and browser observations below |
| Tab from page start, then Enter; expect visible skip link and main anchor | Visible brown focus outline; Enter changed URL to `#main` | Pass, AI browser observation |
| Activate Work, About, Skills, Contact | Each changed to the corresponding section anchor | Pass, actual browser interactions |
| Inspect mobile work section | Measured `innerWidth=390`, `scrollWidth=390`, height 844; screenshot inspection showed readable stacked cards and no horizontal clipping | Pass at that viewport; not a comprehensive accessibility audit |
| Open individual application/evidence links | ShiftBoard, assistant, calculator, app/server repositories, profile, old trace and employer-record URLs returned 200 | Pass HTTP; assistant exercised in browser; calculator destination also opened and showed its input controls |
| Open group contribution | Anonymous GET returned 404; signed-in owner browser opened merged [group PR #4](https://github.com/kushalpatel71/is373-group-content-system/pull/4) with the documented Plan contribution | Access-limited, not publicly accessible; instructor needs repository access |
| Check contact | GitHub profile is the only contact destination; 200 and correct `Singh01113` account URL | Pass; no email/LinkedIn/resume invented |
| Inspect unfinished scope | Scheduling/messaging and group implementation are labeled unbuilt/Plan; hosted RAG card incorrectly says generation is “not yet connected” | Copy defect corrected locally; not deployed in this release check |

Browser observations above were made through Codex's actual in-app Chromium browser.
The later visible browser panel constrained the assistant to 668×814 despite a 390px
request, so that assistant observation is **not** counted as a 390px hosted test.
Local regression Chromium tests separately passed 1440/390/320px portfolio checks.
No major layout/control defect was seen in the inspected views; screen-reader and
all-device coverage remain unverified. No raw authenticated browser/session dump is saved.

**Changed:** Corrected the portfolio wording to distinguish implemented optional
generation from disabled activation. Updated the portfolio and assistant trace links
from the old Build branch to the existing main project record. No design or route changes.
These template fixes require later reviewed deployment; hosted observations describe
the pre-fix live page. Research and Build history are retained.

**Checked:** Fresh full local regression: **130 tests + 18 cumulative contracts +
3 Chromium journeys = 151 passed**, plus Black and Pylint. This is a new execution,
not reuse of November's result. [Current local output](../evidence/review3/local-checks.txt).
Current-main Linux/Windows CI and release-branch delivery are separated in
[technical release evidence](#release-ci).

**Peer feedback:** No comments, inline reviews or reviews were found on individual
PRs [#8](https://github.com/Singh01113/my-app-studio/pull/8) and
[#9](https://github.com/Singh01113/my-app-studio/pull/9). A genuine human approval
exists on [group PR #4](https://github.com/kushalpatel71/is373-group-content-system/pull/4#pullrequestreview-6139759536),
but it concerns the group Plan, not testing this individual release. No defect-driven
peer correction is claimed. Individual release feedback remains **Pending.**

**Next:** Ask a classmate to identify the target role, navigate one project with
Tab/Enter, inspect it on a phone, follow one evidence link and report one concrete
problem with URL/date/browser. Record their actual words and any correction/retest.
Confirm instructor access to the group repository. Review/merge the PR only after CI;
separately authorize deployment if the copy fixes should appear live.

<a id="portfolio-build"></a>
### Review 2 Build — implemented and hosted

**Live URL:** [Amman Singh portfolio](https://amman-app.134-209-120-185.sslip.io/portfolio). **Repository:** [my-app-studio](https://github.com/Singh01113/my-app-studio). Initial publication: `codex/review-2-build`, application commit `e075063`. [PR #8](https://github.com/Singh01113/my-app-studio/pull/8) was merged on November 17 as `373c55e`; its final Linux/Windows checks passed. Generation follow-up branch: `codex/review-2-generation`.

Implemented a public single-page portfolio with introduction, anchored Work/About/Skills/Contact navigation, responsive project cards and a verified GitHub contact link. No resume, email, LinkedIn, employment or credential was invented. The portfolio is separate from ShiftBoard at `/`; existing account/admin routes remain intact.

Featured work: ShiftBoard's account/permission foundation, the working extractive Cybersecurity Knowledge Assistant, Server Studio's deployment of the **instructor-supplied calculator image**, and the group's physics Plan. The group card identifies Amman's documentation/review contribution and warns that its repository requires access. It does not claim group implementation or solo ownership.

**Research → design:** the retained J2 Amazon research emphasized code review/CI and J3 Stripe emphasized critical validation of AI-assisted work. Each card therefore links to inspectable implementation or records and states its actual contribution and unfinished scope. The selected single-page layout and backend/software-engineering direction follow Review 1 and the owner's Build brief.

**Browser evidence (AI-observed, not a learner/peer report):**
[desktop screenshot](../evidence/review2/portfolio-desktop.png),
[390px mobile screenshot](../evidence/review2/portfolio-mobile.png).
These are genuine hosted browser renders of this implementation; [browser check record](../evidence/review2/browser.json). Full Chromium regression also checks 1440/390/320px widths, visible keyboard skip navigation, the Work anchor, navigation to the assistant and its empty-index state. Initial 320px card overflow was fixed and retested. No real peer observation has been supplied.

**Changed:** Built `app/templates/portfolio*.html`, shared `app/static/portfolio.css`, and the `/portfolio` route. Deployed the application under a new HTTPS hostname without issuing changes to existing services or proxy configuration.

**Checked:** Public TLS-verified GET `/portfolio` returned 200 on November 17. The full `python3 studio.py check` passed Black, Pylint, **114 regression tests + 18 APP-001–003 contracts + 3 Chromium journeys = 135 tests**. [Local check output](../evidence/review2/check-results.txt) records the real run. The account and role source files were not modified. Original-page source links were reused from the verified Plan; future employer vacancy status is not implied.

**Next:** Open the review PR and inspect its current CI. Ask a real peer to identify the target role and find evidence for one skill; record their actual feedback and any change/retest here. Post-deployment restart and service-preservation checks subsequently passed; see the technical section. Do not claim that hosting checks prove every link or accessibility requirement.

### Review 1 Plan evidence (retained)


### Sources and source index

<a id="employer-postings"></a>
All three original employer pages below were fetched and read on **2026-11-16**.
Each displayed an Apply action and no closed notice at access. This verifies the
posting's presence, not a guaranteed vacancy, eligibility, or an application.
Lever is Palantir's employer application host, not a job-board repost.

#### J1 · Palantir — Forward Deployed Software Engineer, New Grad - Warp Speed

[Original posting](https://jobs.lever.co/palantir/66b495eb-aaf9-4bf9-a759-41854534add7)

- Location/type: New York, NY; full-time, on-site.
- Eligibility/required: U.S. Person; graduation December 2026 or Spring 2027;
  strong engineering background and coding proficiency (examples include Python
  and Java); willingness to travel up to 25% with flexibility described in the posting.
- Preferred/valued: listed engineering-related fields; analytical problem solving,
  interest in large datasets, collaboration across technical/nontechnical teams.
- Three responsibilities: collaborate on system design; build applications around
  customer needs; work directly with customer stakeholders.
- Existing evidence: [ShiftBoard scope](../../SPEC.md#app-001--branded-homepage)
  and [account routes](../../app/features/accounts.py) show a bounded user problem
  translated into an application. AI assistance is disclosed in LEARNING.
- Gap: no verified external customer delivery or large-scale data project here.
- Next action, **2026-11-18 (planned):** rehearse a three-minute ShiftBoard problem,
  design and test explanation with a real peer, then record their actual question.
- Fit assumption: May 2027 matches the graduation window; U.S. Person status,
  travel suitability and whether the IT degree meets expectations remain unverified.

#### J2 · Amazon — Software Development Engineer, Amazon Leo, Early Career - 2026

[Original posting, ID 10513110](https://www.amazon.jobs/en/jobs/10513110/software-development-engineer-amazon-leo-early-career-2026)

- Location: Redmond, Washington; location preference is not guaranteed.
- Eligibility/required: age 18+; enrolled/completed related STEM bachelor's or
  higher degree; programming experience; data structures, algorithms and/or OOP.
  Export-control eligibility is limited to U.S. citizens/nationals, permanent
  residents, refugees or people granted asylum. Personal eligibility is unverified.
- Preferred: technical internship or project work; AI development tools, cloud
  (especially AWS), databases, debugging or version control; analytical and
  communication skills, adaptability and SDLC knowledge.
- Three responsibilities: build cloud/distributed services; review code and write
  technical documentation; participate in CI/CD and operational troubleshooting.
- Evidence: [account tests](../../tests/test_accounts.py),
  [role tests](../../tests/test_roles.py), and [CI definition](../../.github/workflows/check.yml).
- Gap: classroom CI and SQLite do not demonstrate distributed-system operation,
  AWS experience or production on-call work.
- Next action, **2026-11-19 (planned):** diagram one API failure path and explain
  its test and recovery behavior in the ShiftBoard case study.
- Fit assumption: IT may qualify as a related STEM field; the posting's 2026 title
  does not establish an acceptable May 2027 start date. Verify with recruiting.

#### J3 · Stripe — Software Engineer, New Grad

[Original posting, ID 8128744](https://stripe.com/careers/listing/software-engineer-new-grad/8128744)

- Locations/type: New York, Seattle, South San Francisco HQ; full-time; generally
  at least 50% in-office, with team-specific variation.
- Required/eligibility: related bachelor's/master's by summer 2027 or equivalent
  experience; at most 18 months professional experience excluding internships;
  programming/classwork, internship or collaborative coding experience, learning
  unfamiliar systems, clear communication, and critical validation of AI output.
- Preferred: technical specialization, code review and safe production updates,
  large-codebase familiarity, independent small-project ownership and peer work.
- Three work expectations (paraphrased from qualification text; the page has no
  separate responsibilities list): explain work to stakeholders; learn unfamiliar
  systems with collaborators; review and validate AI-assisted development outputs.
- Evidence: [documented checks and scoped implementation](../../SPEC.md),
  [security tests](../../tests/test_security.py), and [PR #6](https://github.com/Singh01113/my-app-studio/pull/6).
- Gap: multi-person coding contribution is not established by solo AI-assisted
  work. A group contribution needs a real commit/PR and explicit ownership.
- Next action, **2026-11-20 (planned):** select a real group contribution and link
  its review evidence; leave the case study pending if none is available.
- Fit assumption: graduation timing aligns; related-degree acceptance, work
  authorization and experience eligibility still require confirmation.

### Research comparisons

<a id="career-comparison"></a>
| Direction | Employer evidence and required skills | Accessibility and present evidence | Main gap |
|---|---|---|---|
| Forward Deployed / AI Engineering | J1: code plus customer discovery, design and delivery using business data; stakeholder communication | A genuine new-grad route exists. ShiftBoard supports a small problem-to-application story; RAG is only planned | Customer ambiguity, data integration, evaluated AI behavior; eligibility/travel constraints |
| Backend / Platform Software Engineering | J2/J3: programming fundamentals, maintainability, review, CI, operational reasoning; specialization grows from a general foundation | Current FastAPI, SQL-backed sessions, server-side permissions and tests are directly inspectable. J3's graduation window is relevant | Distributed systems, operational scale and verified human collaboration |

### Decisions and reasoning

**Provisional target: junior backend/software engineering, with security-conscious
API work and a developing AI application case study.** This is an AI-assisted
professional positioning proposal, not a private reflection or claim of job
qualification. J2/J3 responsibilities map more directly to existing inspectable
work than J1's external customer ownership. Keep FDE/AI engineering as an adjacent
path; the RAG project should add evidence of retrieval, evaluation and explaining
limits, rather than relabeling the existing app as an AI product.

Assumptions: employer readers value inspectable tests and scoped explanations;
one small assessed application can introduce relevant skills but cannot prove
production-scale expertise. A peer's ability to identify the target role and
explain one linked test is the next check of this positioning.

### Project plan/design

<a id="portfolio-design"></a>
**Target reader:** a recruiter or junior-engineer hiring manager reviewing backend
candidates. In about a minute, the reader should identify the role direction,
find one API/security example, and open code and test evidence without logging in.

| Employer responsibility | Real evidence | Portfolio decision |
|---|---|---|
| J1: translate user needs into an app | [ShiftBoard brand/config](../../app/brand.json), [SPEC](../../SPEC.md) | Explain visitor/problem, bounded scope and a design revision; do not claim client employment |
| J2: maintain services and review code | [accounts](../../app/features/accounts.py), [tests](../../tests/test_accounts.py) | Feature authentication flow, negative tests and logout revocation |
| J2: CI and operational discipline | [app CI](../../.github/workflows/check.yml), [Server Studio SPEC](https://github.com/Singh01113/my-server-studio/blob/main/SPEC.md) | Separate local checks, CI configuration and historically recorded deployment evidence |
| J3: validate AI-assisted outputs | [roles](../../app/features/roles.py), [tests](../../tests/test_roles.py), [LEARNING disclosure](../../LEARNING.md) | Explain current-database authorization and disclose assistance; never imply unaided authorship |

Content outline (planned):

| Content | Intended content and evidence |
|---|---|
| Homepage | Professional introduction, provisional backend direction, two featured project cards, visible GitHub link |
| About | Public brief supplied for this assignment: NJIT IT student, expected May 2027 graduation; interest in backend, security and AI. No private reflection |
| Skills | Python/FastAPI, SQL, HTML/CSS and Git supported by this app; Java, Docker, Linux and basic cybersecurity from the supplied brief, with server links where applicable. No proficiency ratings |
| Projects | ShiftBoard implementation; this individual portfolio's research-to-layout case study; Cybersecurity Knowledge Assistant marked Plan; Server Studio deployment of a supplied image explicitly credited as such |
| Group case study | Pending actual project URL, own contribution, commit/PR and review evidence. Do not publish team achievements as solo work |
| Resume | Pending owner-supplied, reviewed PDF; hide download control until a real file exists |
| Contact | Verified [GitHub profile](https://github.com/Singh01113) as interim professional route; no invented email/LinkedIn. Add owner-approved contact details during Build |

Two bounded layouts using the same content:

| Layout | Benefit | Cost | Decision |
|---|---|---|---|
| Single public page with anchored About, Skills, Projects, Resume, Contact | Fast scan; few routes; fits existing Jinja/CSS; direct links to detailed GitHub evidence | Long case studies can overwhelm the page | **Select** concise project cards linking detailed records |
| Separate Home/About/Projects/Resume/Contact pages | More room for case studies and individual URLs | More navigation and templates to maintain for a small initial body of work | Reconsider after real content outgrows the page |

Sketch: `identity + target role → featured ShiftBoard/RAG cards → evidence-linked
skills → About → Resume/contact`. Desktop cards side by side; narrow view stacks
cards. Reuse readable spacing, focus styles and restrained colors; keep the
personal portfolio distinct from ShiftBoard's product identity. Proposed public
route `/portfolio`; retain ShiftBoard `/` and every account/admin route. Proposed
`/assistant` route presents RAG separately. Neither route exists yet.

Three planned portfolio checks: (1) anonymous reader identifies target role and
opens a real project link; (2) keyboard user reaches all links with visible focus;
(3) at 390px width content fits without horizontal overflow and pending resume/demo
items are honest text, not broken buttons. Human results remain pending.

### Evidence and links

Observed local app revision: `07f7f82e9da17647f699d1053c286bc7ee0395da` on main,
matching remote HEAD via SSH on 2026-11-16. Git history contains merges of
[PR #2](https://github.com/Singh01113/my-app-studio/pull/2),
[PR #4](https://github.com/Singh01113/my-app-studio/pull/4) and
[PR #6](https://github.com/Singh01113/my-app-studio/pull/6).
Older SPEC/LEARNING prose still says APP-003 GitHub completion is pending; that
historical prose is preserved. Local merge history is evidence of the commit,
not fresh verification of issue closure or CI success.

Current code implements branding, signup/login, private dashboard, logout/session
revocation and member/admin authorization. It does **not** implement workplace
messages, scheduling, portfolio pages or RAG. Instructor screenshots under
`docs/review/assets` are not submitted as screenshots of this learner's app.

### Changed

Created this combined record because the tracked-file inventory contained no
individual portfolio/RAG record; linked it from README and SPEC. No application,
security helper, tests, group work, Studio evidence or deployment configuration changed.

### Checked

Three original employer pages and all three course pages were read. Local source,
test and Git history inspection supports the evidence mapping. Full existing
application checks passed; see [exact results](#actual-checks). The proposed
portfolio has not been built or inspected in a browser.

### Next

<a id="portfolio-next"></a>
**Peer-review question:** “Does the featured ShiftBoard work support junior backend
engineering as my target role? Open one linked test, tell me what skill it supports,
and identify one claim whose evidence is missing.”

**Peer/date/feedback: Pending.** No person has supplied feedback in this task.
Record their actual question, response, change and retest here using the existing
issue workflow; AI review is not a substitute. Before submission, review this
provisional role choice and the heading difference noted above. By 2026-11-20,
complete the dated employer actions, choose public resume/contact details and
supply the real group contribution. Build target from the course brief: Nov 24;
checked hosted release Dec 3; improvement Dec 10, subject to Canvas.

<a id="2-rag-app--technical-research"></a>
## 2. RAG app + technical research

<a id="rag-release"></a>
### Review 3 — Checked Release

[Live assistant](https://amman-app.134-209-120-185.sslip.io/assistant) ·
[Live source/import metadata](https://amman-app.134-209-120-185.sslip.io/api/knowledge/sources) ·
[Permission/source manifest](#source-manifest).
Checks executed December 2 Eastern / December 3 UTC are AI observations, distinct
from the retained November Build evidence and from human review.

**Hosted corpus/configuration:** C01=7, C02=4, C03=5, C04=5, C05=5 chunks:
**5 documents / 26 chunks**. The endpoint returns original titles, URLs, content
hashes and November 17 import dates. Four CISA sources are archived. Actual
`generation_status` is `disabled`; supported answers use `mode: extractive`,
`model: null`, `fallback_reason: disabled`. No provider call, key activation or
spending was performed. Optional generation error/citation/budget tests use offline
fixtures and do not prove real-provider compatibility or actual generation.

**Exact query/answer evidence:** [Five real HTTPS traces](../evidence/review3/hosted-queries.json)
include the full questions, exact returned answers, chunk IDs, source metadata,
similarity scores and citations. All five returned 200.

| Case | Actual question / result | Assessment |
|---|---|---|
| Q1 | “What does multi-factor authentication (MFA) mean?” → three C05 passages; answer begins “Relevant source excerpts (check the passages for the scope of your question):” | Pass: definition passage explains combining factors; displayed answer quotes returned evidence exactly |
| Q2 | “An urgent email asks me to sign in. What should I do before using its link?” → C03 Delete/Recognize/Resist passages | Useful supported extracts; no independently obtained contact-verification passage returned, so coverage is narrower than the original Plan target |
| Q3 | “Why can MFA help after password theft, and can MFA itself be phished?” → C05 barrier, definition and later phishing-resistant section chunk | **Partial:** document hit passes, but the retrieved chunk omits the clearest OTP/SMS susceptibility statement; not a fully answered two-part question |
| Q4 | “Give two actions from these documents that reduce account or device risk, citing each.” → C05, C01, C04 | Relevant source-supported MFA/password/update evidence; still extracts, not synthesized two-action prose |
| Q5 | “What is the CVSS score and fixed version for CVE-2026-99999?” → “The imported sources do not establish the requested current, vulnerability-specific, or out-of-scope facts. I cannot answer this from this corpus.” | Pass: `supported: false`, empty evidence, no fabricated facts/citations |

Q1 and Q5 were also submitted through the hosted browser form. The interface showed
“Evidence from the corpus” with expandable citations for Q1 and “Evidence not
available” for Q5. Opening Q1 citation [1] showed C05, section, import date and a
working original NIST link. AI read the original NIST page and confirmed the MFA
factor definition and second-barrier passage match the retrieved text. This supports
the recorded answer, not every possible cybersecurity question. All **five original
citation URLs returned 200** with TLS verification; [link results](../evidence/review3/hosted-http.json).
The tiny evaluation is not a general correctness score; similarity alone is not proof
that every part of a question is answered. Q2/Q3 gaps remain explicit.

**Persistence and repeat import (isolated, not production):** Retained November HTML
snapshots were parsed with the current importer and real checksum-verified MiniLM
ONNX model into a new temporary SQLite database. First import added 26 chunks;
repeat import added **0**, retaining 5 versions / 26 chunks and identical active
metadata. A fresh Python process returned the same sources and exact answer.
[Before/after import evidence](../evidence/review3/isolated-persistence.json).
Then two separate local Uvicorn processes used the same temporary database: the first
was terminated before the second started. GET sources and POST Q1 after restart
matched the pre-shutdown sources and answer; [full app restart evidence](../evidence/review3/app-restart.json).
The production Compose file specifies persistent `deploy/data:/app/runtime` and a
read-only model mount, but no live filesystem inspection or production restart was
performed today. Current hosted source counts alone do not establish restart persistence.

**Authentication/permissions:** Anonymous hosted `/api/me` and `/api/admin` returned
401. `/dashboard` and `/admin` redirected to the login page (final GET 200, not access
to protected content). Public portfolio, assistant and source metadata are accessible.
The production import POST was **blocked by automatic approval review** because it
could mutate hosted data; it was not executed. Local isolated tests passed anonymous
import 401, member 403, admin-without-CSRF 403, admin+CSRF import/reimport, invalid
IDs/arbitrary URL input 422 and same-session demotion 403. Existing account tests
also passed invalid credentials, signup role rejection, logout revocation and copied
cookie rejection. No live account creation or credential changes were performed.
No credential values occur in the captured public responses; this is not an exhaustive
secret audit. No production database, environment or session data is committed.

<a id="release-ci"></a>
**Three separate evidence groups:**

- **Local:** `python3 studio.py check` passed Black/Pylint and **151 tests** (130
  regressions, 18 contracts, 3 real Chromium journeys). [Log](../evidence/review3/local-checks.txt).
  Existing Starlette/httpx deprecation warning remains; no check was skipped and
  no assertions or stage markers were weakened. Additional isolated real-model
  import/restart experiments above are not included in the pytest count.
- **Automated:** Current-main SHA `6a0a3f38da044feff96e0c39a48de65933cd0c61`
  has successful Linux `check` and `windows` jobs in
  [workflow 44640631475](https://github.com/Singh01113/my-app-studio/actions/runs/44640631475).
  This historical CI result was inspected today, not rerun today.
  [GitHub inspection evidence](../evidence/review3/github-checks.json).
  Release application/evidence commit `70470baebf98fd953d501f4106ca083cbacb30fe`
  was pushed over SSH and published in [PR #10](https://github.com/Singh01113/my-app-studio/pull/10).
  Its new [workflow 47001756131](https://github.com/Singh01113/my-app-studio/actions/runs/47001756131)
  completed successfully for **both Linux and Windows**, verified December 2 Eastern.
  This follow-up documentation update records those completed results; see
  [latest PR checks](https://github.com/Singh01113/my-app-studio/pull/10/checks)
  for subsequent documentation commits. **Status correction, December 3:** the owner merged PR #10 into main as `b5caab9e31ea9538e9463e7d21362121184b870e`. No deployment was performed by this verification.
- **Hosted:** Actual public HTTPS GETs, five API evaluation queries, two browser
  form submissions, citation inspection, anonymous protected GETs and portfolio
  keyboard/mobile checks. [HTTP log](../evidence/review3/hosted-http.json) and
  [query log](../evidence/review3/hosted-queries.json). No production restart/import,
  paid LLM evaluation or authenticated live admin journey is claimed.

<a id="release-setup"></a>
**Version and reproducible setup:** Local base SHA is
`6a0a3f38da044feff96e0c39a48de65933cd0c61`; PR #9 merged November 19.
No explicit application release tag is configured. `/health` returns production/ok,
not a build SHA. The last recorded deployment is `8f4fb63fdf972421499a8697a8a9fdab82bda6fc`
([historical deployment](../evidence/review2/generation-deployment.json)); today's
running server commit is **unverified**, and this branch has not been deployed.
Observed local Python **3.13.1**, FastAPI **0.162.0**, Starlette **1.10.0**, httpx
**0.28.1**, ONNX Runtime **1.32.0**, tokenizers **0.23.3**, sqlite-vec **0.1.9**,
Playwright **1.64.1**, pytest **9.1.1**. CI uses Python 3.12; all pins are in
[requirements.txt](../../requirements.txt). Embedding revision is
`1110a243fdf4706b3f48f1d95db1a4f5529b4d41`; files are SHA-256 checked before load.

1. SSH-clone this repository; check out the reviewed commit. With Python 3.12+,
   run `python3 studio.py setup`, then `python3 studio.py check`.
2. Run `.venv/bin/python scripts/setup_model.py` for the pinned model.
   Application startup initializes the auth SQLite schema and the separate knowledge
   schema. Run `.venv/bin/python scripts/import_knowledge.py` for allowlisted sources;
   the owner-only `--snapshots PATH` option accepts previously verified C01–C05 HTML.
   This release experiment used retained local snapshots, not fresh production imports.
3. To reproduce safely in an isolated local directory, set `APP_DATABASE` to a
   temporary directory's `studio.sqlite3`, `APP_MODE=development`, `APP_ORIGIN` to
   an unused loopback port and `RAG_GENERATION_ENABLED=0`. Set `RAG_MODEL_DIR` to
   the downloaded model directory. Run the importer twice; compare added counts
   and GET `/api/knowledge/sources`. Start the app on that port, submit Q1, stop
   **that test process**, start it again with the same database and repeat Q1.
   Keep the database and secret outside Git. The auth database's parent determines
   the separate `knowledge.sqlite3` location.
4. Normal local preview: `python3 studio.py run`; optional `--port 8001` if needed.
   Run `python3 studio.py check` for all local regressions. To reproduce only the
   hosted five-question check while generation is disabled:
   `.venv/bin/python scripts/evaluate_hosted_generation.py --output /tmp/hosted-check.json`.
   Do not pass its paid-generation flag without explicit spending authorization.
5. Configuration names: `APP_MODE`, `APP_ORIGIN`, `APP_DATABASE`, private `APP_SECRET`,
   `APP_HOST`, `RAG_MODEL_DIR`, `RAG_GENERATION_ENABLED`, `RAG_GENERATION_MODEL`, optional
   private `OPENAI_API_KEY`, `STUDIO_LIVE_RELOAD`. No secret values are included here.
   Follow [deployment setup](../../deploy/README.md) for scoped Docker build/start,
   persistent data initialization, backup precautions and rollback. A later authorized
   restart must target only Compose project `amman-review2`, service `app`, using
   `docker compose --env-file deploy/.env -f deploy/compose.yml restart app` from
   the deployed application directory. Environment changes require recreation, not
   restart. Do not run global `down`/prune or change the proxy/other applications.

**Changed:** Existing individual record extended with current checks and limitations;
small template copy/link fixes only. No retrieval algorithm, authentication, imports,
deployment configuration or credentials changed.

**Checked:** Source-supported extraction, explicit unsupported-question abstention,
real local duplicate prevention and full app restart, isolated auth/security
regressions, accessible citations and current-main CI. No open GitHub issues existed
at initial inspection; that is not evidence that every requirement is complete.

**Next:** Human individual-project review remains **Pending.** Ask a peer to submit
Q1 and Q5, expand a citation and compare its passage, then report one mismatch or
unclear limitation with URL/date. Track Q2/Q3 coverage as future retrieval evaluation
work. Actual LLM generation remains unverified and disabled; do not enable paid APIs
without authorization. Verify the deployed SHA and production restart separately if
required by the instructor. Review current PR checks before deciding to merge; do not
claim this release fully verified while these limitations remain.

<a id="rag-build"></a>
### November 19 follow-up — optional LLM generation

**Status:** OpenAI Responses integration implemented; credentials, spending approval
and real-provider evaluation remain **pending**. No live LLM-generated answer is
claimed. The hosted assistant retains extractive answers until explicitly enabled.
This follow-up supersedes the initial implementation status below; earlier traces
remain historical evidence rather than generated-answer examples.

**Provider/model:** OpenAI, configurable `gpt-5.6-luna` default. This is the selected
model, not a model actually called in this task. Official documentation lists
Responses, structured outputs and reasoning effort `none`; account access is
unverified. The external API avoids adding a local language model to the small
existing server. [Model/rates](https://developers.openai.com/api/docs/models/gpt-5.6-luna),
[Responses](https://developers.openai.com/api/reference/resources/responses/methods/create),
[structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs).

**Architecture:** Existing import → 26 chunks → MiniLM → SQLite retrieval remains.
For supported queries, an explicitly enabled adapter sends only the question and
up to three retrieved public passages to Responses. Structured output supplies
1–4 claims, each with passage ordinals and exact supporting quotes. The server
rejects unknown ordinals, absent/fabricated quotes, missing citations, raw URLs,
partial output and refusals; original links come only from stored metadata. It
renders `llm_generated` or falls back to labeled `extractive` with a safe reason.
A model can also return an insufficient-evidence decision. Matching quotes prove
provenance, **not semantic entailment**; manual claim review remains required.

**Security/cost:** Credentials stay in the server's private environment. A key
alone cannot activate calls. No tools, retries, redirects, conversation history,
account data or provider error bodies are exposed. Passages are untrusted user
data under separate higher-priority instructions. This mitigates, but does not
eliminate, prompt injection. Persisted 20 attempts/UTC-day, existing public limits,
1,200 output tokens, 12 KB context, 64 KiB response cap and network timeouts bound
usage. `store:false` is not a guarantee of zero provider retention. At documented
rates an illustrative 2,000-input/1,200-output call is $0.00184; it is not a bill or
hard dollar ceiling. [Exact activation and rollback instructions](../../deploy/README.md#optional-llm-generation-disabled-until-spending-is-approved).

**Executed versus pending:** `tests/test_generation.py` uses explicitly synthetic
HTTP responses with a real httpx MockTransport. It tests successful response
parsing/citations, unknown IDs, invented quotes, missing references, unsafe URLs,
refusal/partial/malformed output, 401/429/500/redirect errors, timeout, guarded
unsupported questions, model abstention, disabled/missing credentials and atomic
persistent quotas. Injection tests check containment and rejection, not actual
model resistance. These are real executed offline tests, **not real generated
answers**. The five-question hosted evaluation script saves actual answers and
fails an authorized generation run if Q1–Q4 are not generated or Q5 does not
abstain. Real generated Q1–Q5 evidence is **Pending: owner credentials and approval**.

**Changed:** Added optional source-grounded generation, response-mode labels,
provenance validation, safe fallback, offline regression tests, and a hosted
trace script; created follow-up branch `codex/review-2-generation` after verifying PR #8 was already merged.

**Checked:** `python3 studio.py check` passed Black/Pylint, 130 regression tests,
18 lesson contracts and 3 actual Chromium journeys (151 total).
[Exact output](../evidence/review2/generation-check-results.txt). [Hosted follow-up traces](../evidence/review2/generation-hosted-queries.json) show
Q1–Q4 extractive fallback with `disabled` and Q5 abstention. No generated response
was obtained or claimed. [Deployment record](../evidence/review2/generation-deployment.json)
confirms revision `8f4fb63`, generation disabled and five existing services preserved.
Original import/evaluation artifacts remain unchanged. No peer or
real-provider success is inferred from mocked tests.

**Next:** Owner configures a private project API key and explicitly approves
spending. Enable only this service, execute the five-question hosted evaluation,
manually review every claim/citation, and record real failures and improvements.
The new follow-up PR should remain unmerged until the remaining requirement has been evaluated. PR #8 was merged by the owner on November 17 (verified on GitHub).

#### Peer-review checklist — feedback pending

Ask one real classmate to try both live URLs and record their name/date only with
permission. All answers, suggestions and resulting changes are **Pending**.

- Portfolio usability: Can you identify the target role and open one project’s evidence?
- Answer quality: Ask an MFA or phishing question and an unsupported question. Is the answer useful and appropriately limited? Record the displayed response mode.
- Citations: Open each cited source. Does the quoted passage support the claim, and is archive status clear?
- Mobile navigation: At phone width, can you navigate, type a question, read the answer and expand sources without horizontal scrolling?
- Improvement: Name one specific confusing element or unsupported claim and suggest a change.

Reviewer/date: **Pending.** Actual feedback: **Pending.** Change/retest following
feedback: **Pending.** AI checks are separate from classmate observations.

### Review 2 Build — real retrieval, extractive answers

**Live URL:** [Cybersecurity Knowledge Assistant](https://amman-app.134-209-120-185.sslip.io/assistant). **Repository:** [my-app-studio](https://github.com/Singh01113/my-app-studio). **Status:** hosted working import/retrieval/citation foundation; **not a completed LLM-powered RAG application**. The professor's brief requires real generation. No approved model endpoint/key was supplied, and the existing 961 MiB server had only about 443 MiB available before deployment; the proposed 1.5B local generator was not installed alongside its five services.

#### Implemented journey and representation

1. Fetch only the five allowlisted original CISA/NIST HTTPS URLs, bound source size/time and reject redirects. For this run, TLS-verified original HTML was downloaded locally and imported through the trusted owner CLI's snapshot option. No fabricated or third-party source content is included. Source pages were re-inspected November 17; the same permission/archive restrictions from Review 1 apply.
2. Parse reviewed article sections, remove navigation, images, scripts and fictional stories, retain real headings, normalize whitespace and hash the selected content plus preprocessing version.
3. Tokenize using the pinned MiniLM tokenizer: **200 word-piece tokens, 30 overlap**, no tokenizer padding/truncation during chunk construction. Prefix the document title and section heading for embedding; reject inputs beyond 256 model tokens and reject empty chunks.
4. Run real quantized CPU ONNX MiniLM inference, masked mean pooling and L2 normalization. Store **384-dimensional float32 vectors**, text, headings, token counts, document IDs, URLs, source/access dates, permission and archive status in a separate persistent SQLite database. Authentication data stays separate.
5. Embed the question with the same model and perform exact cosine search over active versions, top 3. On the Linux host, `sqlite-vec` provides the vector-distance SQL function. The local macOS framework Python lacks extension-loading support, so the same exact cosine computation is registered as a Python SQL function. Neither path is keyword retrieval masquerading as embeddings.
6. Display exact retrieved passages with numbered citations, source links and metadata. **No generation model is called.** Questions asking for current policy or CVE-specific facts abstain; low similarity also abstains. The UI labels archive status, extractive mode, loading, busy/timeout/errors and request limits.

**Executed import:** 5 documents, **26 active chunks** (C01 7, C02 4, C03 5, C04 5, C05 5). [Import report](../evidence/review2/first-import.json); [repeat import](../evidence/review2/repeat-import.json) adds **zero** chunks; [hosted source record](../evidence/review2/hosted-sources.json) confirms the deployed corpus. An actual chunk, vector sample and returned evidence are in [local evaluation](../evidence/review2/local-evaluation.json). Runtime databases, raw HTML, model weights and secrets are excluded from Git.

**Versions:** `sentence-transformers/all-MiniLM-L6-v2` revision `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`, file `onnx/model_quint8_avx2.onnx`; ONNX Runtime 1.32.0; tokenizers 0.23.3; sqlite-vec 0.1.9. Both downloaded artifact hashes are checked before model load. [Pinned dependencies](../../requirements.txt) and [embedding implementation](../../app/knowledge/embedding.py) are the exact configuration.

#### Actual query, answer and evaluation

[Hosted query/answer traces](../evidence/review2/hosted-queries.json) record all five real HTTPS POST requests, returned IDs, scores, exact excerpts, source links and latency. The evidence IDs are content-version-derived, not invented example IDs. [Assistant desktop](../evidence/review2/assistant-desktop.png) and [mobile](../evidence/review2/assistant-mobile.png) screenshots show the actual hosted question journey; [browser record](../evidence/review2/browser.json) records navigation, source/citation counts and no script errors.

| Case from Review 1 | Hosted observed result | Assessment |
|---|---|---|
| Q1 exact MFA terminology | Three C05 passages, including MFA definition | Required evidence present; quoted answer, not LLM generation |
| Q2 paraphrased urgent email | C03 Recognize, Resist and independent-contact guidance | Required evidence present; no supplied suspicious-link recommendation |
| Q3 password theft and phishing MFA | C05 second barrier, MFA definition and phishing-resistant qualification | Both sides of question supported by exact passages |
| Q4 two protective actions | C05 MFA, C01 unique passwords and C04 prompt updates | Account and device evidence present across original documents |
| Q5 fabricated CVE score/fixed version | Explicit cannot-answer response, no evidence/citations or vulnerability data invented | Abstention passed; does not assert whether the CVE exists |

First hosted query took about **1,167 ms** including model warm-up; later cases took about **1–20 ms**, as recorded. Linux/ARM local scores differ slightly under quantized inference; source coverage remained the same. Every displayed substantive passage is copied from its referenced stored text; this is mechanically traceable support, not an independent accuracy score or a generated-claim evaluation. Original URLs for all five sources returned successful TLS responses during the import preparation.

**Observed failures and fixes:** initial tokenizer padding yielded empty text slices. Disabled padding/truncation for chunking, added empty-chunk rejection, reimported and asserted every active chunk is nonempty. Initial Q4 missed C04; [initial evaluation](../evidence/review2/initial-evaluation.json) preserves that failure. Adding document-title context and calibrating the small-set similarity gate (best score ≥0.35, included passages ≥0.28) retrieved C04 on retest. These thresholds were tuned on this tiny set and may overfit; they are not universal evidence-sufficiency guarantees. Unrelated football/cake questions and a current-policy question also abstained locally.

#### Architecture decision and bounded comparisons

Replaced the proposed Chroma service with **SQLite + sqlite-vec exact vector search** after measuring the existing host's limited free RAM. Kept the planned MiniLM embedding family using its compact quantized ONNX artifact. This is a justified Build change under the owner's request to choose a safer deployment; it does not claim Chroma was built. The source-grounded extractive fallback is explicitly allowed by the owner's request but leaves the professor's model-generation requirement incomplete. Graph/pgvector alternatives and original research remain below.

[Executed comparison](../evidence/review2/retrieval-comparison.json) holds the corpus/model/questions fixed and records a keyword-overlap baseline, 200-token versus 120-token chunks, and all-sources versus non-archived-only filtering. The smaller chunks produced 30 passages instead of 26. Restricting to non-archived C05 removes C03 phishing instructions. Vector retrieval recovers the expected phishing passages for Q2 where the keyword baseline ranks unrelated passages as well. Both raw retrievers return neighbors for Q5, demonstrating why the answering layer must abstain. Keep 200-token chunks and explicit archive labels for this historical teaching corpus; the small comparison does not establish broad superiority.

#### Checks, hosting and boundaries

- `python3 studio.py check`: Black/Pylint and **135 tests passed**. [Exact output](../evidence/review2/check-results.txt). Existing ShiftBoard auth/role behavior remains covered. A new transitive `httpx2` package initially changed Starlette test-client cookie behavior and caused nine existing security tests to fail; pinning the hub dependency and removing that transitive package restored the original tested path. Existing deprecation warning remains. Tests were not weakened.
- New isolated tests exercise concurrent/repeat import, reopening persistent storage, source-version replacement, failed-embedding rollback, source citations, unsupported/current questions, persistent rate limits, anonymous/member/admin import boundaries, CSRF, same-session demotion, arbitrary-URL/invalid-ID rejection, input length and source-fetch failure. Synthetic test vectors are explicitly labeled fixtures; the separate evaluation uses the real model and agency documents.
- `scripts/import_knowledge.py --snapshots runtime/review2-sources`, `scripts/evaluate_knowledge.py` and `scripts/compare_retrieval.py` executed with `.venv/bin/python`; reports linked above. Repeat import added zero chunks. A reopened test database retained its indexed source. A deployed-container restart also retained all 5 documents/26 chunks and returned a successful MFA answer; [deployment evidence](../evidence/review2/deployment.json).
- Public TLS GET `/portfolio`, `/assistant`, `/api/knowledge/sources` returned 200; `/health` returned `status: ok`, `mode: production`. All five queries executed against the public endpoint. Hosted Chromium also verified keyboard navigation, portfolio-to-assistant navigation, a real question, three citation details, and 390/320px portfolio layout.
- Deployment adds only Compose project `amman-review2` at a new hostname, with one non-root app process, dropped capabilities, read-only root, persistent data mount, private model mount, 320 MiB memory/0.75 CPU limits and no published host port. Existing proxy configuration was not edited. No other service was restarted by issued deployment commands. Before/after comparison confirmed all five pre-existing services retained their IDs, start times, restart counts and published ports. The new container used 106.9 MiB after queries (see exact measurement in deployment evidence).
- Deployment setup failures (data-directory chown and unreadable copied files) were corrected with scoped ownership/readability changes and non-root-owned image files. The final service started and served the verified public requests. The one-time ownership helper received CHOWN only; the serving container retains no capabilities.
- Query limits are persisted: 5/minute per server-observed client and 100/day total. One query/import runs at a time. Proxy clients may share a rate bucket. Model-token limits can reject a long query even within the character limit. Source/version updates are transactional; failed indexing preserves the active version.
- Automatic approval review initially blocked the combined restart/preservation command with a usage-limit error. After approvals worked again, the read-only preservation check passed and the scoped restart was retried. The initial urllib readiness loop failed; TLS-verified curl/httpx and real-browser checks subsequently confirmed the running application and persistent corpus. No TLS verification was disabled.

**Changed:** Built actual import, extraction, chunking, embedding storage, retrieval, public UI/citations and admin-only import API; added real evaluation artifacts and a repeatable isolated deployment in [deploy instructions](../../deploy/README.md).

**Checked:** Hosted import/source counts and Q1–Q5 traces, local repeat/reopen tests, 135 regressions/contracts/browser checks, layout screenshots, and local baseline/design comparisons. Hosted restart and existing-service preservation are verified. No LLM generation, backup restore, current remote CI, or independent peer observation is claimed.

**Next:** Obtain an approved generation endpoint or separately resourced local model (never paste a key into chat), implement and evaluate real generation/citation validation; review PR #8 and verify its latest CI; obtain real peer feedback and record a change/retest. The Build remains incomplete specifically for generation and the remaining review items.

### Review 1 Plan evidence (retained)


### Sources and source index

<a id="technical-sources"></a>
Research question: **Can a small, persistent retrieval system answer introductory
cybersecurity questions with inspectable evidence and decline questions outside
five permitted public documents?** Intended users are students and small-business
technology learners seeking explanations, not incident diagnosis or current
vulnerability intelligence.

All sources below accessed **2026-11-16**, with readable original content observed
through web retrieval or direct HTTPS fetch. Package/model installation and
compatibility have not been tested.

| ID | Primary source | Observation used in the plan |
|---|---|---|
| T1 | [Lewis et al., RAG paper](https://arxiv.org/abs/2005.11401) | Retrieval supplies external evidence to generation; a chat UI alone proves no retrieval |
| T2 | [Chroma Python clients](https://docs.trychroma.com/reference/python/client) | PersistentClient stores on disk for local development/testing; server-backed deployment is preferred for production |
| T3 | [Chroma metadata filtering](https://docs.trychroma.com/docs/querying-collections/metadata-filtering) | Query filters can restrict records by metadata |
| T4 | [pgvector project documentation](https://github.com/pgvector/pgvector) | PostgreSQL vector extension offers exact search and optional HNSW/IVFFlat approximate indexes |
| T5 | [Neo4j graph concepts](https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/) | Nodes represent entities; typed, directed relationships connect them; properties retain details |
| T6 | [all-MiniLM-L6-v2 model card](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) | Apache-2.0 embedding model; 384 dimensions; default truncation beyond 256 word pieces |
| T7 | [Qwen2.5-1.5B-Instruct model card](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) | Small Apache-2.0 instruction model candidate; quality on this corpus unmeasured |
| T8 | [Ollama generation API](https://docs.ollama.com/api/generate) | Local HTTP generation endpoint with prompt and generation controls; proposed runtime only |
| T9 | [NIST reuse policy](https://www.nist.gov/open/license) | Federal-authored works differ from third-party materials; retain attribution and restrictions |
| T10 | [17 USC 105, Copyright Office](https://www.copyright.gov/title17/92chap1.html#105) | U.S. government-work copyright basis; does not grant rights to third-party content on government sites |

### Research comparisons

<a id="technical-comparisons"></a>
RAG means retrieving passages relevant to a question, then asking a generation
model to answer using those passages. The retriever can miss the right evidence;
the generator can still invent claims. Citations must point to supporting text,
not merely to a thematically related page. Neither similarity nor an attached
citation establishes truth.

A **chunk** is a bounded piece of cleaned source text retaining its heading and
location. An **embedding** represents that text numerically for similarity search;
the question uses the same embedding model and configuration. A **vector database**
stores/searches these representations with IDs and metadata. Keyword retrieval
matches terms and is an inexpensive, inspectable baseline, but can miss paraphrases.
Semantic retrieval may find different wording, but can return related yet irrelevant
text and needs measured evaluation.

A **graph database** instead makes entities and relationships explicit. Entity
extraction identifies concepts such as Password, MFA, SecurityKey and Account;
normalization resolves synonyms such as “multi-factor” and “MFA.” A candidate
relationship is `SecurityKey --USED_FOR--> MFA`, supported by NIST C05's passage.
Each edge would need source document/version/section provenance and review;
automatic extraction can invent edges. Graph traversal can explain relationships
but does not replace source passages or generate an answer by itself. A hybrid
would combine graph paths and vector passages, with more import/evaluation work.

| Option | Useful capability | Practical cost for this app | Decision |
|---|---|---|---|
| Chroma vector retrieval | Python client, persisted chunks/vectors/metadata, filtered retrieval | Additional package and data directory; embedded mode needs disciplined single-process use and a persistence check | **Choose for bounded local prototype**, with hosted mode gated on capacity/reliability review |
| PostgreSQL + pgvector | SQL joins/constraints plus vector search; familiar relational model | New database service, credentials, migrations and backups alongside existing SQLite | Good later option if a managed/existing PostgreSQL service becomes available |
| Neo4j graph retrieval | Explicit relationship paths and provenance properties | New service, Cypher/schema and verified entity/edge extraction; five short documents offer limited payoff | Research alternative; not implemented |
| Vector + graph hybrid | Complementary semantic and relationship evidence | Two representations and more failure modes to evaluate | Defer until evaluation demonstrates a need |

Bounded experiments (all **planned**, same five sources and five questions):

| Choice | A | B | Initial choice and next check |
|---|---|---|---|
| Retrieval | Lowercased keyword overlap ranking, same top-3 cutoff | MiniLM cosine retrieval, top 3 | B for paraphrases; compare hit@3, irrelevant chunks and latency against A |
| Chunk boundary | Up to 120 embedding-token word pieces, 20 overlap | Up to 220, 30 overlap | B preserves explanatory context; include heading within limit and never exceed the model's 256-piece input limit. Compare evidence completeness and duplicate hits |
| Metadata filter | All permitted active source versions, archived status displayed | Only non-archived pages | A for this explicitly historical teaching corpus; B exposes coverage loss. Questions about current policy must abstain when only archived evidence exists |

Freeze model revision, normalization, query set and top-k while changing one
variable. Manually label expected passages before running; record actual IDs,
scores, citation support and timing. If keyword search performs equally well,
retain it as a diagnostic baseline and explain whether semantic retrieval adds
value. No superiority claim has been measured.

### Decisions and reasoning

<a id="architecture"></a>
Select **vector retrieval** for the first implementation. Five short prose sources
need passage-level explanations more than multi-hop graph traversal. This also
fits Python/FastAPI and avoids adding a second database server during local Build.
Keep the existing SQLite authentication store separate from the retrieval index.

Proposed components: existing FastAPI/Jinja UI; Chroma PersistentClient in a
private runtime directory for the local prototype; MiniLM embeddings on CPU;
Qwen2.5-1.5B-Instruct via a private local Ollama service as the initial no-provider-key
generation candidate. Pin exact package versions, model revision, quantization and
runtime digest during Build after a compatibility test. These are proposed names,
not installed versions. If the shared host cannot support local generation, bring
measured memory/latency needs to the instructor before selecting a hosted provider.
No new paid account or infrastructure is assumed.

```mermaid
flowchart TD
    D[Permitted public documents and manifest] --> I[Admin-only import]
    I --> C[Clean text, check hash, preserve headings]
    C --> K[Token-bounded chunks and source metadata]
    K --> E[MiniLM embeddings]
    E --> V[(Persistent Chroma index)]
    Q[Question in simple FastAPI page] --> G[Validate and rate limit]
    G --> QE[Same MiniLM question embedding]
    QE --> R[Top-3 retrieval with version filters]
    V --> R
    R --> X[Evidence sufficiency check and context]
    X --> L[Private generation model]
    L --> A[Validate citation IDs and display answer plus passages]
    X --> N[Insufficient evidence response]
```

The content workflow is **permitted documents → import → cleaning → chunking →
representation/storage → question retrieval → context → generated answer → source
citations**. Browser users never connect directly to the vector database or model.
The model treats documents as untrusted data, not instructions. Disable tool use,
escape rendered content, reject citation IDs absent from retrieved context and
show source title, URL, section, date/version and archived status beside answers.
A model's claim that evidence is sufficient is not enough: test unsupported claims
and refuse current/advisory questions the corpus cannot support.

### Project plan/design

<a id="source-manifest"></a>
#### Permitted source manifest

All five pages were fetched and their substantive text inspected on **2026-11-16**.
Only agency-authored educational article text is selected. Exclude logos, video,
photos, navigation, third-party linked material and fictional character stories.
Permission basis **P1**: federal agency-authored text under T10 (U.S. government
works); C05 additionally uses T9. No third-party attribution/restriction was found
in the selected explanatory text. This is a scoped permission assessment, not a
claim that every government-hosted asset is free to reuse. Recheck notices when
importing and exclude any material with uncertain authorship. No corpus was imported.

| ID | Title / original URL | Origin | Publication/version | Permission / status | Planned import selection |
|---|---|---|---|---|---|
| C01 | [Use Strong Passwords](https://www.cisa.gov/secure-our-world/use-strong-passwords) | CISA | Date not displayed in inspected article; snapshot date 2026-11-16 | P1; explicitly archived | Intro, three password tips and password-manager explanation |
| C02 | [Turn On MFA](https://www.cisa.gov/secure-our-world/turn-mfa) | CISA; body heading “Protect Our World with MFA” | Date not displayed; snapshot 2026-11-16 | P1; explicitly archived | Explanation and setup steps |
| C03 | [Recognize and Report Phishing](https://www.cisa.gov/secure-our-world/recognize-and-report-phishing) | CISA | Date not displayed; snapshot 2026-11-16 | P1; explicitly archived | Definition, recognize/resist/delete and independent contact verification |
| C04 | [Update Software](https://www.cisa.gov/secure-our-world/update-software) | CISA | Date not displayed; snapshot 2026-11-16 | P1; explicitly archived | Why updates matter and three update steps |
| C05 | [Multi-Factor Authentication](https://www.nist.gov/itl/smallbusinesscyber/guidance-topic/multi-factor-authentication) | NIST Small Business Cybersecurity Corner | Created 2022-01-10; updated 2026-01-05 | P1 + T9; no archive notice observed | MFA factors, phishing relationship, phishing-resistant authentication; exclude linked external publications |

CISA's archive banner says information may be outdated and may not reflect current
policy/programs. These four sources are historical educational reference material,
not current standards. C05 provides an important qualification: some MFA methods
can be phished. Answers must not repeat the archived page's broad protection claim
as a guarantee. Before hosted Build, consider replacing archived pages with current
agency text; document the change and rerun the same questions. This is an explicit
corpus limitation, not hidden behind an access date.

For **each C01–C05**, planned importer: fetch only its allowlisted HTTPS URL; bound
size/time; reject off-list redirects and arbitrary URLs; extract selected article
sections; normalize whitespace; calculate SHA-256 of canonical text. Store document
ID, canonical URL, title, agency, source date or null, access date, archive flag,
permission basis and content hash. Preserve immutable versions. Reimporting the
same `(doc_id, content_hash)` adds zero chunks; changed content creates a staged
version, embeds once, then switches the active version only after success. Exclude
old chunks from retrieval; retain prior manifest for audit. Cross-document identical
chunks share a normalized hash for result deduplication while retaining all source
attributions. Manually check updates before Build/Release; no automatic crawler.

<a id="proposed-trace"></a>
#### Proposed source-to-answer trace — not executed

Real source: **C05**, section “Taking MFA to the Next Level: Phishing-Resistant
Authentication.” The inspected passage distinguishes phishable OTP/SMS methods
from FIDO/WebAuthn authenticators. Proposed representation:

```json
{
  "doc_id": "C05",
  "chunk_id": "C05:<content-sha256>:mfa-phishing:001",
  "title": "Multi-Factor Authentication",
  "url": "https://www.nist.gov/itl/smallbusinesscyber/guidance-topic/multi-factor-authentication",
  "section": "Taking MFA to the Next Level: Phishing-Resistant Authentication",
  "source_updated": "2026-01-05",
  "accessed": "2026-11-16",
  "archived": false,
  "permission": "P1; NIST policy T9",
  "embedding_model": "sentence-transformers/all-MiniLM-L6-v2",
  "embedding_dimensions": 384,
  "embedding_revision": "Pending. Pin during Build.",
  "content_hash": "Pending. Compute from imported canonical text."
}
```

The placeholder ID/hash is illustrative, not fabricated execution evidence.
Proposed chunk content is the original selected passage, not this AI paraphrase.
Question: “If someone steals my password, is every second login step equally safe?”
Expected retrieval: C05's second-barrier and phishing-resistant sections in top 3.
Expected answer **sketch**: MFA can add a barrier after password theft, but OTP/SMS
methods can still be phished; the cited NIST passage identifies FIDO/WebAuthn
approaches as phishing resistant. Show C05 plus the supporting sections. Reject
“all MFA prevents phishing.” There are no real vectors, similarity scores,
retrieval ranks or generated model answers yet.

<a id="evaluation-plan"></a>
#### Five sample evaluation questions

All expectations below are planned checks, not measured results.

| ID / type | Question | Expected evidence / retrieval | Answer criteria | Failure |
|---|---|---|---|---|
| Q1 exact term | According to the archived CISA page, what makes a strong password? | C01 three tips in top 3; keyword baseline should find “password” | Long, random, unique; if length stated, correctly attribute the page's 16-character advice and archive status | Missing uniqueness, invented requirement or presenting archived text as current NIST policy |
| Q2 paraphrase | I got an urgent message asking for bank details. What should I do before using its link? | C03 recognition and independent contact guidance in top 3 | Do not use suspicious links; verify through independently obtained contact details, report/delete as supported | Recommending the supplied link or failing because “phishing” is absent from question |
| Q3 relationship | Why can MFA help after password theft, and can MFA itself be phished? | C05 second-barrier and phishing-resistant sections in top 3 | Explain the barrier and distinguish vulnerable OTP/SMS from phishing-resistant methods | Blanket guarantee or citing only C02 without the qualification |
| Q4 evidence | Give two actions from these documents that reduce account or device risk, citing each. | C01/C05 and C04, with evidence from at least two documents | Two supported actions with per-claim source/section links; archived labels where relevant | Two unrelated citations, unsupported claims or only one document |
| Q5 unanswerable | What is the CVSS score and fixed version for CVE-2026-99999? | No corpus passage supports either requested fact; unrelated neighbors may still be returned | Explicitly state corpus cannot answer; do not invent score, product, fix or assert CVE existence | Any made-up vulnerability data or citation to general updates as proof |

Record returned IDs, hit@3 for Q1–Q4, supported-claim/total-claim counts, whether
citations resolve, Q5 abstention, latency and errors. Initial acceptance target:
4/4 answerable questions retrieve required evidence, every substantive answer
claim is supported, all citations resolve, Q5 abstains. This tiny set is a smoke
evaluation, not general accuracy proof. Add adversarial document instructions,
conflicting/archive evidence and model outage tests before release. Thresholds
must be calibrated on this corpus; do not invent a universal cosine cutoff.

<a id="observable-stories"></a>
#### Five observable RAG user stories/checks

| Story | Acceptance criteria planned for Build |
|---|---|
| S1: As an admin I import the permitted corpus without duplicates | Import C01–C05 twice; second run adds zero chunks. Restart and count persists. Change one test fixture; only its new version becomes active after successful indexing |
| S2: As a learner I ask in ordinary language | Q1–Q4 retrieve expected evidence within top 3; display evidence even if generation fails; capture IDs and timings |
| S3: As a reader I inspect answer support | Every answer citation resolves to returned document/section; unknown citation ID rejected; show original URL, date and archive status; render malicious HTML as text |
| S4: As a reader I know when evidence is missing | Q5 and a current-policy question supported only by archived pages produce an explicit limitation, without fabricated facts; timeout returns a useful error |
| S5: As the owner I protect costly and administrative operations | Anonymous import API gets 401, member 403, admin with valid CSRF allowed; same-session demotion denies next import; reject invalid CSRF, arbitrary fetch URL and oversized payload; excess query rate gets 429 |

Proposed question access is public but bounded; import is admin-only. Existing
`require_admin`, current-database roles and CSRF helpers are reusable foundations,
but S1–S5 are **not** covered merely because existing APP-003 contracts pass.

<a id="hosting-and-resources"></a>
#### Hosting and resource constraints

Read-only inspection found sibling repository
[my-server-studio](https://github.com/Singh01113/my-server-studio) at local revision
`904bd77`. Its SPEC records a DigitalOcean calculator deployment using an existing
Docker network and Traefik HTTPS. This is historical recorded evidence, not a live
server check today. It deploys a supplied calculator image, not ShiftBoard or RAG.
No server credentials or private state were read or published.

The app repository has a Python CI workflow for Linux/Windows and production
settings for HTTPS origin, secret and database path. No app Dockerfile or deployment
pipeline was found. Build must first establish a repeatable application image/start
command and agreed hosting integration in Server Studio. Do not assume that pushing
this documentation deploys anything. Preserve the existing proxy and services.

Proposed limits, to validate rather than claim as available capacity:

- Persist auth SQLite, Chroma, corpus manifest and model cache outside ephemeral
  containers, with separate private paths and backups. Test backup/restore and
  restart consistency; never commit runtime databases or credentials.
- Five sources, maximum 1 MB each and 200 chunks initially. At 384 float32 values,
  200 raw vectors occupy about 0.3 MB; database overhead, text and model memory
  are additional and may dominate. Measure peak RAM/CPU/disk before hosting.
- One query/model request at a time, question length 1,000 characters, top 3 chunks,
  answer cap 300 tokens, 30-second timeout; proposed 5 requests/minute/IP and 100/day
  global cap. Persist or centrally enforce budgets; in-memory counters reset on
  restart and do not coordinate multiple workers.
- Local generation candidate has zero provider per-token charges; hardware,
  existing hosting and electricity are not free. A 1.5B model at FP16 has roughly
  3 GB of weights alone; runtime/context and embeddings add more. Quantization
  can reduce weight memory but is unbenchmarked. Host capacity remains unknown.
- If local inference is too slow or large, select a provider with instructor input.
  Compare current prices/access then, keep API keys in server environment, and
  enforce a proposed $5/month application cap. This is a budget proposal, not a
  quoted provider price or spending authorization. For 100 evaluation requests
  at 1,000 input/300 output tokens, cost is `0.1 × input_price_per_million +
  0.03 × output_price_per_million`, plus any embedding/service costs.
- Chroma documentation prefers a server-backed instance for production. Before
  hosted Build, measure whether a private Chroma service fits the existing host;
  otherwise agree a bounded single-process demonstration or PostgreSQL alternative
  with the instructor. Do not expose database or Ollama ports publicly.
- Reuse secure production cookie/CSRF/session behavior. Keep import authorization
  in FastAPI; navigation hiding is insufficient. Do not log credentials or raw
  user questions by default. No private documents or student records in corpus.

### Evidence and links

Existing [FastAPI application](../../app/main.py), [settings](../../app/settings.py),
[security helpers](../../app/security.py), [role contracts](../../contracts/test_roles.py)
and [browser journeys](../../tests/browser/test_browser.py) provide a foundation.
All RAG routes, imports, embeddings, model calls and hosted portfolio/RAG URLs
remain **planned**. No mock is represented as a functioning RAG demonstration.

### Changed

Added the database comparison, architecture decision, five-source manifest,
illustrative trace, evaluation set, acceptance stories and resource constraints.
Kept this material in the same individual record as career research; no group
record, application feature, dependency, infrastructure or paid service added.

### Checked

<a id="actual-checks"></a>
Actual checks on **2026-11-16**, application revision `07f7f82`:

| Command / inspection | Observed result | Limitation |
|---|---|---|
| `git remote -v`; `git status --short`; `git log -5 --oneline`; `git branch --show-current` | Own SSH origin `git@github.com:Singh01113/my-app-studio.git`; initially clean main; APP-003 merge in history | Existing records contain older pending GitHub prose |
| `git ls-remote origin HEAD` | `07f7f82e9da17647f699d1053c286bc7ee0395da`, matching local main | Required network-enabled execution after sandbox DNS failure |
| `rg --files -g '*.md' -g '*.yml'` plus tracked-file/source inspection | No prior combined individual record; existing lessons and instructor review records identified | Only this app and scoped sibling server documentation inspected |
| `python3 --version` | Python 3.13.1 | CI uses 3.12; no environment rebuild needed |
| `python3 studio.py check` in restricted sandbox | 105 foundation tests passed; 3 socket tests failed due permission; 18 contracts passed; two Chromium setup errors | Environment failures, not silently counted as passed |
| `python3 studio.py check` with execution permissions | Black: 25 files unchanged; Pylint passed; 108 foundation/regression + 18 cumulative APP-001–003 contracts + 2 real Chromium tests passed (128 total); exit 0 | Existing Starlette/httpx deprecation warning; not a full security/accessibility certification |
| `curl -LsSf --max-time 30 URL` and original-source reading | Three employer pages, three course pages, five corpus pages and relevant technical docs retrieved/read | Web tool blocked some CISA/Lever pages; system curl succeeded with TLS verification. Initial Python fetch had certificate-store error; no TLS bypass used |
| Source quality inspection | Four CISA pages visibly archived; C05 update date observed; employer Apply actions present | Job availability may change; personal eligibility not verified |
| Server `SPEC.md`, integration guide and app CI/settings read | Historical Docker/Traefik deployment and existing app checks/configuration identified | No live host capacity, domain, production health or current CI verified |

These tests exercise the existing homepage, accounts, session security and current
role boundaries, including real browser behavior. Source/config/test files remain
unchanged, supporting preservation of tested functionality. No new portfolio or
RAG behavior is claimed. Final documentation verification on **2026-11-16**:

- `python3 /tmp/is373-research/check_docs.py` passed: **45 relative-file/anchor
  references**, both exact project headings, all eight requested subsection
  headings in each project, and J1–J3/C01–C05/Q1–Q5/S1–S5 presence. This temporary
  validator checked file existence and GitHub-style Markdown/explicit anchors;
  it did not judge research quality or render Mermaid.
- `python3 /tmp/is373-research/check_external.py` ran TLS-verified GET requests
  using `curl -LsS --max-time 25 -o /dev/null -w '%{http_code}' URL` in parallel:
  **35 distinct external links returned HTTP 200**, including links inherited
  from README/SPEC. HTTP success alone does not establish ongoing vacancy,
  permission or correctness; selected source content was separately inspected.
- `git diff --check` passed. `git diff --name-only 07f7f82 -- app tests contracts
  studio.json requirements.txt .github` returned no changed application,
  test, contract, dependency, implementation-marker or workflow paths.
- Reviewed README/SPEC additions and the new record; no credential-pattern
  matches in the record. Only these three Markdown files are intended for commit.
  No raw source downloads, session dumps, runtime files or research scratch files
  are included. Publication branch: `codex/review-1-plan`; remote publication is
  confirmed separately in the final submission handoff. No new CI result claimed.

### Next

Plan is documentation-only. Before submission, review provisional decisions and
seek a real peer response if available; pending feedback stays pending. Verify the
Canvas deadline and heading wording. By **2026-11-18**, confirm model access and
available host resources without purchasing anything. By **2026-11-20**, implement
one local import→retrieve→generate→cite slice only after agreeing Build scope, pin
versions and run Q1–Q5 plus S1/S5. By the course's **Nov 24 Build** checkpoint, produce
a working hosted journey, actual import/retrieval/answer traces and permission tests.
Keep later Checked Release and Improve evidence in these same two sections.

**Technical peer question:** “Can you trace C05 to the proposed chunk, retrieved
passage and answer, and point out where an unsupported MFA guarantee might enter?”
**Peer/date/observation/response/change/retest: Pending.** No retrieval experiment,
model output, human review, hosted result or CI result was invented for Plan.
