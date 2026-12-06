# Final Products publication · December 6, 2026

Owner requested a public page on the existing portfolio with two complete articles,
accurate contributions, design/research, tests, review evidence and limitations,
plus deployment and an exact Canvas URL. This is an individual-project publication,
not completion of a Studio lesson or a new learner reflection.

- Index: https://amman-app.134-209-120-185.sslip.io/portfolio/final-products
- Portfolio article: https://amman-app.134-209-120-185.sslip.io/portfolio/final-products/portfolio-career-research
- Technical article: https://amman-app.134-209-120-185.sslip.io/portfolio/final-products/cybersecurity-rag-technical-research

AI drafted the articles from the existing reviewed LEARNING summary and dated
individual record at `8bbce06`. No new learner quote, explanation or observation
was solicited or invented. Historical employer research is labeled historical.
Individual peer feedback remains pending; group Plan approval is attributed only
to the group. Generation remains disabled and real-provider validation unclaimed.

The new index/article routes are public, with a template-name allowlist and 404 for
unknown articles. Navigation and styles reuse the existing portfolio. Historical
research/evidence links are pinned to `8bbce06`; the public repository link remains
available for current code. The existing portfolio's previously documented factual
corrections are included in publication. Pending four-passage retrieval changes
remain outside this release.

## Checks

[Full local log](local-checks.txt): Black/Pylint, 132 regressions, 18 cumulative
contracts, 4 actual Chromium journeys = 154 passed. Initial formatting was fixed;
the sandbox initially blocked loopback tests, then the authorized full run passed.
No stage marker or existing assertion was weakened. The Starlette/httpx deprecation
warning remains.

The new browser journey follows the index and both article links anonymously,
checks headings/full content and 1440/390/320px layouts, returns to the index and
requires an unknown article to return 404. Separately, the existing production
source plus only the seven page files was previewed locally at 1440/390px; all
three pages rendered without overflow. AI inspected actual rendered screenshots.
These are AI checks, not a human peer review or exhaustive accessibility audit.

## Deployment boundary

Seven page files overlay the existing deployed source: `portfolio.py`, portfolio
CSS/base/home template, index and both article templates. The source archive excludes
credentials, environments, databases and model files. A strict archive check initially
rejected macOS metadata before source mutation; a clean Python tar archive corrected
that packaging issue. The previous image is retained as
`amman-review2:before-final-products-20261206`; original page files are backed up
privately in the existing deployment directory. Only Compose service `app` is rebuilt
and recreated. No proxy, domain, pipeline, data import, paid API activation or other
service update is included. This is a scoped overlay on the deployed source, not a
claim that all current Git branch changes are live.

Final deployment hashes/image and preservation results: [deployment.json](deployment.json).
Public HTTPS and anonymous browser results: [public-verification.json](public-verification.json).
The records distinguish this publication from dated application evaluation.
