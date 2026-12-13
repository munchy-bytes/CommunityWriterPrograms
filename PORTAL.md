# Community Writer Programs — review preview

Munchy Bytes is extending the original [CommunityWriterPrograms](https://github.com/malgamves/CommunityWriterPrograms) project by Daniel Madalitso Phiri and contributors. The upstream README, CONTRIBUTING.md and MIT license remain unchanged. The existing README contains historical upstream data; this preview does not endorse its active status or rates.

## Preview

The static site is in `docs/`. For local testing from the repository root:

    python -m http.server 8000 --directory docs

Open http://localhost:8000. No paid API, login, tracking or external JavaScript is required. The initial catalog contains 43 discovery leads, 11 preliminary page observations and zero approved active opportunities. A default filter shows checked pages; unreviewed leads are explicitly separate. Payment mentions do not imply an approved offer, published amount or eligibility. Paused and redirected entries are not active opportunities. AI-assisted notes must undergo independent review.

## Rebuild

Checkout the exact Opportunity Core commit listed in config/core-revision.txt in a separate local directory and install its requirements. Run:

    python tools/build_preview.py --core /path/to/opportunity-core
    python tools/build_preview.py --core /path/to/opportunity-core --check

CI checks the generated view against the actual core candidate pipeline. Any pin change requires updating the workflow ref and regenerating the preview.

## Launch gate

Do not enable public Pages deployment until the maintainer has reviewed the preview and approved publication scope and source metadata reuse. Source access/reuse permissions remain pending; automated live collection is disabled. No provider data is scraped by CI. The page is marked noindex and robots disallow indexing, which is not access control. The repository and notes themselves are public. The production publication engine, authenticated approvals, source onboarding, final active listings and update schedules remain future work.

To host an approved preview on Pages, an administrator may select Deploy from a branch, master /docs in Settings > Pages. Do not describe that preview as a verified live directory. The Pages setting is not modified by this PR.
