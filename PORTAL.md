# Community Writer Programs — review preview

[Munchy Bytes](https://munchy-bytes.github.io/), an independent community initiative for open knowledge, accessible learning and professional growth, is extending the original [CommunityWriterPrograms](https://github.com/malgamves/CommunityWriterPrograms) project by Daniel Madalitso Phiri and contributors. The upstream list in README, CONTRIBUTING.md and MIT license are preserved; a fork attribution note has been added. The existing README contains historical upstream data; this preview does not endorse its active status or rates.

## Preview

The static site is in `docs/`. For local testing from the repository root:

    python -m http.server 8000 --directory docs

Open http://localhost:8000. No paid API, login, tracking or external JavaScript is required. The initial catalog contains 43 discovery leads, 24 preliminary page observations and zero approved active opportunities. The default section shows preliminary advertised recruitment, with separate review and paused/moved sections. Search, topic, compensation and application filters, local favorites and grid/list switching are supported. Advertised amounts are source observations only; no approved offers or guaranteed rates. See AUDIT_QUEUE.md for the 19 remaining leads. Paused and redirected entries are not active opportunities. AI-assisted notes must undergo independent review.

## Rebuild

Checkout the exact Opportunity Core commit listed in config/core-revision.txt in a separate local directory and install its requirements. Run:

    python tools/build_preview.py --core /path/to/opportunity-core
    python tools/build_preview.py --core /path/to/opportunity-core --check

CI checks the generated view against the actual core candidate pipeline. Any pin change requires updating the workflow ref and regenerating the preview.

## Launch gate

The maintainer enabled public Pages for the clearly labelled review preview. Keep production publication and live collection disabled until source permission and independent review gates are satisfied. Source access/reuse permissions remain pending; automated live collection is disabled. No provider data is scraped by CI. The page is marked noindex and robots disallow indexing, which is not access control. The repository and notes themselves are public. The production publication engine, authenticated approvals, source onboarding, final active listings remain future work. ChatGPT-assisted periodic review is separate from GitHub's disabled live source collector.

Pages is configured from master /docs. Do not describe that preview as a verified live directory. The Pages setting is not modified by this PR.
