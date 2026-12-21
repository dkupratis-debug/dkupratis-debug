<p align="center">
  <a href="https://dkupratis-debug.github.io/labs/ci-coverage/" title="Compare the two test runs in the CI Coverage Diff lab">
    <picture>
      <source media="(max-width: 620px)" srcset="assets/sunset-run-mobile.svg" />
      <img src="assets/sunset-run.svg" width="1000" alt="Compare two passing Chromium runs in the CI Coverage Diff lab. Run A had 12 tests. Run B had 9 and missed 3 checkout tests. David Kupratis, Durango, Colorado. A steam train crosses the Animas River." />
    </picture>
  </a>
</p>

<p>
  <strong>Both runs passed. What changed?</strong><br />
  <a href="https://dkupratis-debug.github.io/labs/ci-coverage/">Find the three missing checkout tests</a>
</p>

Select **Follow** on [my profile](https://github.com/dkupratis-debug) for debugging guides and reusable tests.

### Software engineer · Python, TypeScript, APIs and QA automation

I’m **[Dave Kupratis](https://dkupratis-debug.github.io/about-david-kupratis/)**. I turn support tickets into regression tests. I draw on [20+ years in IT](#experience) to build Python APIs and TypeScript tools for QA.

<p align="center">
  <picture>
    <source media="(max-width: 620px) and (prefers-reduced-motion: reduce)" srcset="assets/profile-typing-mobile-still.svg" />
    <source media="(max-width: 620px)" srcset="assets/profile-typing-mobile.svg" />
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/profile-typing-still.svg" />
    <img src="assets/profile-typing.svg" width="475" alt="Animated text typing Python, TypeScript, APIs, and QA automation." />
  </picture>
</p>

<p align="center">
  <a href="https://dkupratis-debug.github.io/"><strong>Portfolio</strong></a> ·
  <a href="./assets/david-kupratis-project-brief.pdf?raw=true">Project brief (PDF)</a> ·
  <a href="https://www.linkedin.com/in/davidkupratis">LinkedIn</a> ·
  <a href="https://dkupratis-debug.github.io/journal/">Blog</a>
</p>

[Featured projects](#featured-projects) · [Recorded demos](#recorded-demos) · [All sections](#profile-guide) · [Contact](#contact)

**Languages** · [Full developer stack ↓](#developer-stack) · [Projects by role ↓](#what-changed)

<p>
  <a href="https://github.com/dkupratis-debug/ticket-triage-service/blob/main/src/ticket_triage/main.py#L12-L36"><img src="assets/stack/python.svg" height="44" alt="Python logo" title="Python · Ticket Triage API" /></a>
  <a href="https://github.com/dkupratis-debug/ticket-triage-service/blob/main/web/src/api.ts#L1-L20"><img src="assets/stack/typescript.svg" height="44" alt="TypeScript logo" title="TypeScript · Typed API client" /></a>
  <a href="https://github.com/dkupratis-debug/invoice-reconciliation/blob/main/reconcile.mjs#L66"><img src="assets/stack/javascript.svg" height="44" alt="JavaScript logo" title="JavaScript · Invoice matching" /></a>
  <a href="https://github.com/dkupratis-debug/FlaskAppEnhanced/blob/main/tools/dashboard/collector.py#L270-L323"><img src="assets/stack/sql.svg" height="44" alt="SQL logo" title="SQL · Dashboard queries" /></a>
</p>

## Featured projects

Six repositories are listed in the table. Recorded demos from five of them are in the next section. For FlaskAppEnhanced, [try the interactive JSON example](https://dkupratis-debug.github.io/labs/json-echo/).

| Project | What it does | Stack | Try it |
| --- | --- | --- | --- |
| [**Ticket Triage Service**](https://github.com/dkupratis-debug/ticket-triage-service) | Support ticket API and web app. Rules suggest a category and priority, agents can correct them, and a regression test checks that corrections survive a rerun. | FastAPI · PostgreSQL · React · TypeScript · Docker | [Walkthrough](https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1) |
| [**Invoice Reconciliation**](https://github.com/dkupratis-debug/invoice-reconciliation) | Compares two invoice CSV exports in the browser and flags missing invoices, duplicates, and amount or currency mismatches. Runs fully client-side. | JavaScript · CSV | [Live demo](https://dkupratis-debug.github.io/invoice-reconciliation/) |
| [**Status Monitor**](https://github.com/dkupratis-debug/status-monitor) | Uptime monitor and public status page. Shows 24-hour and 7-day uptime, last check time and overdue checks, and separates missing checks from failures. | FastAPI · PostgreSQL · React · TypeScript | [Live dashboard](https://dkupratis-debug.github.io/status-monitor/) |
| [**Playwright QA Demo**](https://github.com/dkupratis-debug/playwright-qa-demo) | End-to-end browser tests for sign-in, inventory, cart and checkout on a practice store. [Recorded Chromium CI run: 12 passed](https://github.com/dkupratis-debug/playwright-qa-demo/actions/runs/46774249004). | Playwright · pytest · GitHub Actions | [Code](https://github.com/dkupratis-debug/playwright-qa-demo) |
| [**CI Regression Report**](https://github.com/dkupratis-debug/ci-regression-report) | Compares CI test reports by test ID to catch new failures, skipped checks and lost coverage. In the recorded example it found 3 missing checkout tests. | Python · JSON | [Walkthrough](https://dkupratis-debug.github.io/labs/ci-coverage/) |
| [**FlaskAppEnhanced**](https://github.com/dkupratis-debug/FlaskAppEnhanced) | Flask app scaffold with CSRF protection, rate limits, security headers, tests and CI. | Flask · pytest · Ruff | [Try JSON](https://dkupratis-debug.github.io/labs/json-echo/) · [Code](https://github.com/dkupratis-debug/FlaskAppEnhanced) |

### From symptom to a test

Pick a failure you can reproduce, then inspect the evidence.

<p align="center">
  <a href="https://dkupratis-debug.github.io/labs/json-echo/" title="Reproduce the JSON value bug in the Flask lab">
    <picture>
      <source media="(max-width: 1200px)" srcset="assets/debug-route-mobile.svg" />
      <img src="assets/debug-route.svg" alt="A debugging route: reproduce a JSON value bug, protect value and type with a regression test, and verify the merged fix and CI. Durango-inspired railway with three stops." />
    </picture>
  </a>
</p>

- **Preserve the input.** [Try the Flask JSON lab](https://dkupratis-debug.github.io/labs/json-echo/) with `false`, `0` and `[]`. Check the returned value **and its type**; HTTP 200 alone cannot tell you whether the data survived. [Inspect the original handler](https://github.com/dkupratis-debug/FlaskAppEnhanced/blob/d340e7720edb21d273e60724b501c476736c379b/app/__init__.py#L197-L202).
- **Account for every test.** [Compare the recorded CI reports](https://dkupratis-debug.github.io/labs/ci-coverage/). Both runs passed, but matching test IDs reveals three missing checkout checks.
- **Triage one run.** [JUnit Triage](https://github.com/dkupratis-debug/junit-triage) turns JUnit XML into Markdown or JSON, grouping failures and errors by their reported exception types without copying raw diagnostic logs. This Python CLI summarizes one run; CI Regression Report compares runs.
- **Protect one workshop slot.** [Workshop Booking](https://github.com/dkupratis-debug/workshop-booking) uses SQLite transactions and a partial unique index to keep at most one active reservation per predefined slot. [Inspect the concurrent HTTP test](https://github.com/dkupratis-debug/workshop-booking/blob/7feddd2d61aefbbc1b4cf546b2bb45a9741f04d5/tests/test_concurrency.py#L93-L139), then [run the local fictional Durango demo](https://github.com/dkupratis-debug/workshop-booking#run-locally). Successful retries keep their reservation ID; cancellation keeps the original record. It demonstrates concurrency and retries, not public booking or authentication.
- **Limit what leaves the service.** [Read the Status Monitor response test](https://github.com/dkupratis-debug/status-monitor/blob/678222a97a6af6a8c7250375b86f21d720609a23/tests/test_internal.py#L106-L131). It checks the returned counts and keeps monitored URLs out of the response.

**Merged:** [JSON echo fix and regression tests](https://github.com/dkupratis-debug/FlaskAppEnhanced/pull/118) (pull request #118).

The labs use fictional inputs or recorded runs. Follow the linked source and tests to verify each example.

### Recorded demos

Select a clip to open that repository.

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/ticket-triage-service">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/ticket-triage-demo.png" />
          <img src="assets/demos/ticket-triage-demo.gif" width="420" alt="Demo of Ticket Triage Service. The ticket list filters by status, category, and priority. The March invoice ticket shows a suggested billing category and high priority, with Save override and Run triage again." />
        </picture>
      </a>
      <br />
      <a href="https://github.com/dkupratis-debug/ticket-triage-service"><strong>Ticket Triage Service</strong></a>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/invoice-reconciliation">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/invoice-reconciliation-demo.png" />
          <img src="assets/demos/invoice-reconciliation-demo.gif" width="420" alt="Demo of Invoice Reconciliation. A fictional CSV comparison reviews 7 invoice IDs, with 2 matches and 5 to review: an amount difference, a currency difference, a source-only invoice, a duplicate ID, and a ledger-only invoice." />
        </picture>
      </a>
      <br />
      <a href="https://github.com/dkupratis-debug/invoice-reconciliation"><strong>Invoice Reconciliation</strong></a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/status-monitor">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/status-monitor-simulator.png" />
          <img src="assets/demos/status-monitor-simulator.gif" width="420" alt="Demo of the Status Monitor incident simulator. An outage and recovery timeline opens an incident after two HTTP 503 checks and resolves it on the following successful check. Rules for one, two, and three failures are compared." />
        </picture>
      </a>
      <br />
      <a href="https://github.com/dkupratis-debug/status-monitor"><strong>Status Monitor</strong></a>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/playwright-qa-demo">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/playwright-checkout-smoke.png" />
          <img src="assets/demos/playwright-checkout-smoke.gif" width="420" alt="Demo of the Playwright checkout smoke test on the Swag Labs practice store. The run shows the inventory, an item added to the cart, checkout information for Jordan Lee, and an order confirmation." />
        </picture>
      </a>
      <br />
      <a href="https://github.com/dkupratis-debug/playwright-qa-demo"><strong>Playwright QA Demo</strong></a>
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/ci-regression-report">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/ci-regression-report-demo.png" />
          <img src="assets/demos/ci-regression-report-demo.gif" width="420" alt="Demo of CI Regression Report in a terminal. The sample comparison prints review required, a new failure, a new skip, tests now passing, one added test, and one removed test, then exits with status 1." />
        </picture>
      </a>
      <br />
      <a href="https://github.com/dkupratis-debug/ci-regression-report"><strong>CI Regression Report</strong></a>
    </td>
  </tr>
</table>

**Project replays**

<p align="center">
  <a href="https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="assets/ticket-triage-featured-still.webp" />
      <img src="assets/ticket-triage-featured-replay.gif" width="820" alt="Animation of a fictional missing-invoices ticket. Rules suggest Billing and Urgent. The agent sets How-to and Low, and both corrections survive the rerun." />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://dkupratis-debug.github.io/invoice-reconciliation/">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="assets/invoice-reconciliation-still.webp" />
      <img src="assets/invoice-reconciliation-replay.gif" width="500" alt="Animation of a fictional invoice comparison showing two matches and five invoices to review." />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://dkupratis-debug.github.io/status-monitor/#example">
  <picture>
    <source media="(max-width: 620px)" srcset="assets/status-window-mobile.svg" />
      <img src="assets/status-window.svg" width="900" alt="Animated diagram: one successful check shows 100% observed uptime and 0.35% coverage, leaving 287 periods unknown." />
  </picture>
  </a>
</p>

<p align="center">
  <a href="https://dkupratis-debug.github.io/status-monitor/">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="assets/status-monitor.png" />
      <img src="assets/status-monitor-replay.gif" width="660" alt="Animation of the Status Monitor dashboard with 24-hour and 7-day uptime, recent checks, and the last recorded check." />
    </picture>
  </a>
</p>

**Also:** [Support QA Toolkit](https://github.com/dkupratis-debug/support-qa-toolkit) (turns sample tickets into structured bug reports) · [API Test Suite](https://github.com/dkupratis-debug/api-test-suite) (pytest API contract tests) · [Log Watcher](https://github.com/dkupratis-debug/log-watcher) (flags error spikes in growing logs) · [Log Spike Action](https://github.com/dkupratis-debug/log-spike-action) (released GitHub Action for error spikes in CI logs, usable as dkupratis-debug/log-spike-action@v1)


### Railroad scenes

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/durango-still.webp" />
    <img src="assets/durango-motion.webp" width="900" alt="Animation of an amber locomotive passing a Durango station." />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/colorado-rail-still.webp" />
    <img src="assets/colorado-rail-arrival.webp" width="720" alt="Animation of a model switcher arriving on a Colorado mountain railroad at blue hour." />
  </picture>
</p>

<p align="center">
  <img src="assets/switcher.svg" width="680" alt="Animated side view of a center-cab model locomotive, with its trucks and headlight labeled." />
</p>

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/dispatch-profile-still.webp" />
    <img src="assets/dispatch-profile-motion.webp" width="680" alt="Animation of a railroad dispatch studio. Two locomotives arrive in the mountains as a terminal reads Ticket In, Tests Pass, and Route Clear." />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/durango-defense-still.webp" />
    <img src="assets/durango-defense-motion.webp" width="700" alt="Animation of a fictional defensive-security scene: an amber 44-tonner and a teal switcher, with a terminal typing Hash Match, Grants OK, and Spike Flagged." />
  </picture>
</p>

<p align="center">
  <img src="assets/durango-express.svg" width="960" alt="Animated steam train crossing a Colorado trestle at twilight." />
</p>

## What changed?

When a model locomotive stops on my workbench in Durango, I check what changed. I do the same with software. Pick a question to investigate, then check my work.

| Read a walkthrough | Try a demo | Verify the result |
| --- | --- | --- |
| **[Software engineering](https://dkupratis-debug.github.io/software-engineer/)** | [Does a manual correction survive another triage run?](https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1) | [Regression test](https://github.com/dkupratis-debug/ticket-triage-service/blob/119c6abe7bf84782a9184d9ecb0d6a8a436bd52c/tests/test_tickets.py#L177-L201) |
| **[QA automation](https://dkupratis-debug.github.io/qa-automation/)** | [Which three checkout tests disappeared?](https://dkupratis-debug.github.io/labs/ci-coverage/) | [Recorded runs](https://github.com/dkupratis-debug/ci-regression-report/blob/bef981d3384a412dc64123065d3b153e62292c5d/examples/playwright/README.md) |
| **[Support engineering](https://dkupratis-debug.github.io/support-engineer/)** | [Why can 100% uptime hide gaps in monitoring?](https://dkupratis-debug.github.io/status-monitor/#example) | [Coverage test](https://github.com/dkupratis-debug/status-monitor/blob/678222a97a6af6a8c7250375b86f21d720609a23/tests/test_status.py#L225-L242) |
| **[Defensive security](https://dkupratis-debug.github.io/cybersecurity/)** | [Who gained owner access without changing the total?](https://dkupratis-debug.github.io/labs/recovery-review/#access) | [Access test](https://github.com/dkupratis-debug/access-review-diff/blob/317438106688aff28ede7a1e24e5621bf261cd86/tests/test_published_example.py#L21-L28) |

The Chromium runs are recorded. The other examples use fictional data. No login required.

Browse related work in [software engineering](https://dkupratis-debug.github.io/#role-software), [QA automation](https://dkupratis-debug.github.io/#role-qa), [support engineering](https://dkupratis-debug.github.io/#role-support) or [cybersecurity](https://dkupratis-debug.github.io/#role-security).

<a href="https://dkupratis-debug.github.io/labs/ci-coverage/">
  <picture>
    <source media="(max-width: 620px)" srcset="assets/checkout-diff-mobile.svg" />
    <img src="assets/checkout-diff.svg" width="900" alt="Diagram of two Chromium runs that both passed. The second ran 9 of 12 tests and omitted order completion, first name, and postal code." />
  </picture>
</a>

<details>
<summary>See the three homepage findings and replay the test comparison</summary>

- **Tests.** I deliberately skipped checkout on the second run of the same commit. Matching the test IDs revealed three missing checks for order completion, first name and postal code. [See the gaps](https://dkupratis-debug.github.io/#case-tests/result) · [Reproduce the comparison](https://github.com/dkupratis-debug/ci-regression-report/blob/bef981d3384a412dc64123065d3b153e62292c5d/examples/playwright/README.md).
- **Outage.** The [timeline](https://dkupratis-debug.github.io/#case-outage/result) starts the incident at 09:00 UTC. The second failure confirms it at 09:05. [Raise the threshold](https://dkupratis-debug.github.io/labs/signal-replay/) to three and those two failures never open an incident. [Read the rule](https://github.com/dkupratis-debug/dkupratis-debug.github.io/blob/main/labs/signal-replay/model.mjs).
- **Access.** `builder-01` went from maintainer to owner. That change accounts for [two of four grant differences](https://dkupratis-debug.github.io/#case-access/result).

<a href="https://dkupratis-debug.github.io/labs/ci-coverage/">
  <picture>
    <source media="(max-width: 620px)" srcset="assets/checkout-diff-mobile.svg" />
    <img src="assets/checkout-diff.svg" width="900" alt="Diagram of two Chromium runs that both passed. The second ran 9 of 12 tests and omitted order completion, first name, and postal code." />
  </picture>
</a>

</details>

[Featured projects](#featured-projects) · [Recorded demos](#recorded-demos) · [Project walkthroughs](#project-walkthroughs) · [Defensive security](#defensive-security) · [Invoice incident](#dispatch-board) · [Experience](#experience) · [Railroad artwork](#railroad-artwork)

## Developer stack

Select a logo to see where I used it. The Linux example shows my tests running on Ubuntu in GitHub Actions.

**Languages**

<p>
  <a href="https://github.com/dkupratis-debug/ticket-triage-service/blob/main/src/ticket_triage/main.py#L12-L36"><img src="assets/stack/python.svg" height="44" alt="Python logo" title="Python · Ticket Triage API" /></a>
  <a href="https://github.com/dkupratis-debug/ticket-triage-service/blob/main/web/src/api.ts#L1-L20"><img src="assets/stack/typescript.svg" height="44" alt="TypeScript logo" title="TypeScript · Typed API client" /></a>
  <a href="https://github.com/dkupratis-debug/invoice-reconciliation/blob/main/reconcile.mjs#L66"><img src="assets/stack/javascript.svg" height="44" alt="JavaScript logo" title="JavaScript · Invoice matching" /></a>
  <a href="https://github.com/dkupratis-debug/FlaskAppEnhanced/blob/main/tools/dashboard/collector.py#L270-L323"><img src="assets/stack/sql.svg" height="44" alt="SQL logo" title="SQL · Dashboard queries" /></a>
</p>

**Web UI**

<p>
  <a href="https://github.com/dkupratis-debug/dkupratis-debug.github.io/blob/main/index.html"><img src="assets/stack/html5.svg" height="44" alt="HTML logo" title="HTML · Portfolio markup" /></a>
  <a href="https://github.com/dkupratis-debug/dkupratis-debug.github.io/blob/main/style.css"><img src="assets/stack/css3.svg" height="44" alt="CSS logo" title="CSS · Responsive layouts" /></a>
  <a href="https://github.com/dkupratis-debug/ticket-triage-service/blob/main/web/src/App.tsx#L1-L35"><img src="assets/stack/react.svg" height="44" alt="React logo" title="React · Triage interface" /></a>
</p>

**APIs and data**

<p>
  <a href="https://github.com/dkupratis-debug/ticket-triage-service/blob/5a61969cb1eb6ef631dccbd27f8a20853c79fbdf/src/ticket_triage/routes.py#L72-L109"><img src="assets/stack/fastapi.svg" height="44" alt="FastAPI logo" title="FastAPI · Ticket routes" /></a>
  <a href="https://github.com/dkupratis-debug/FlaskAppEnhanced/blob/main/app/__init__.py#L8-L91"><img src="assets/stack/flask.svg" height="44" alt="Flask logo" title="Flask · Application setup" /></a>
  <a href="https://github.com/dkupratis-debug/status-monitor/blob/main/.github/workflows/ci.yml#L17-L58"><img src="assets/stack/postgresql.svg" height="44" alt="PostgreSQL logo" title="PostgreSQL · Test database" /></a>
  <a href="https://github.com/dkupratis-debug/ticket-triage-service/blob/5a61969cb1eb6ef631dccbd27f8a20853c79fbdf/src/ticket_triage/db.py#L27-L44"><img src="assets/stack/sqlalchemy.svg" height="44" alt="SQLAlchemy logo" title="SQLAlchemy · Database sessions" /></a>
</p>

**Testing and delivery**

<p>
  <a href="https://github.com/dkupratis-debug/playwright-qa-demo/blob/2bc10331dbb5084d280331838ef5af502be4007a/tests/test_checkout.py#L40-L77"><img src="assets/stack/pytest.svg" height="44" alt="pytest logo" title="pytest · Checkout tests" /></a>
  <a href="https://github.com/dkupratis-debug/playwright-qa-demo/blob/2bc10331dbb5084d280331838ef5af502be4007a/tests/test_checkout.py#L40-L77"><img src="assets/stack/playwright.svg" height="44" alt="Playwright logo" title="Playwright · Browser automation" /></a>
  <a href="https://github.com/dkupratis-debug/status-monitor/blob/main/.github/workflows/ci.yml#L17-L58"><img src="assets/stack/githubactions.svg" height="44" alt="GitHub Actions logo" title="GitHub Actions · CI workflow" /></a>
  <a href="https://github.com/dkupratis-debug/ticket-triage-service/blob/main/Dockerfile"><img src="assets/stack/docker.svg" height="44" alt="Docker logo" title="Docker · API container" /></a>
  <a href="https://github.com/dkupratis-debug/status-monitor/blob/main/.github/workflows/ci.yml#L17-L58"><img src="assets/stack/linux.svg" height="44" alt="Linux logo" title="Linux · Ubuntu CI runner" /></a>
</p>

[View the stack on my portfolio](https://dkupratis-debug.github.io/#skills) · [Project notes](https://dkupratis-debug.github.io/dave/) · [Icon credits](assets/stack/NOTICE.txt)

## Tech stack

<p>
  <img src="assets/stack/python.svg" height="40" alt="Python logo" title="Python" />
  <img src="assets/stack/typescript.svg" height="40" alt="TypeScript logo" title="TypeScript" />
  <img src="assets/stack/javascript.svg" height="40" alt="JavaScript logo" title="JavaScript" />
  <img src="assets/stack/sql.svg" height="40" alt="SQL logo" title="SQL" />
  <img src="assets/stack/fastapi.svg" height="40" alt="FastAPI logo" title="FastAPI" />
  <img src="assets/stack/flask.svg" height="40" alt="Flask logo" title="Flask" />
  <img src="assets/stack/react.svg" height="40" alt="React logo" title="React" />
  <img src="assets/stack/postgresql.svg" height="40" alt="PostgreSQL logo" title="PostgreSQL" />
  <img src="assets/stack/sqlalchemy.svg" height="40" alt="SQLAlchemy logo" title="SQLAlchemy" />
  <img src="assets/stack/pytest.svg" height="40" alt="pytest logo" title="pytest" />
  <img src="assets/stack/playwright.svg" height="40" alt="Playwright logo" title="Playwright" />
  <img src="assets/stack/githubactions.svg" height="40" alt="GitHub Actions logo" title="GitHub Actions" />
  <img src="assets/stack/docker.svg" height="40" alt="Docker logo" title="Docker" />
  <img src="assets/stack/linux.svg" height="40" alt="Linux logo" title="Linux" />
</p>

**Support and IT background:** SAP ERP · NetSuite / ERP · AWS · Microsoft 365 · Google Workspace · security hardening

## Project walkthroughs

Longer notes for four of the repositories in the featured table.

### Ticket Triage Service

**A human correction should survive automation.** In this fictional example, a rule suggests Billing and Urgent. An agent changes the ticket to How-to and Low. The API generates an override message from those choices. My regression test checks that rerunning triage preserves both choices and the message.

**[Permissions test](https://github.com/dkupratis-debug/ticket-triage-service/blob/56b37d4a32be4ee8fc4bab2e173f425792c71fba/tests/test_auth.py#L122-L171)** · Agents can open a ticket. Only an admin can close it.

[Walkthrough (no login)](https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1) · [Case study](https://dkupratis-debug.github.io/#case-ticket-triage) · [Regression test](https://github.com/dkupratis-debug/ticket-triage-service/blob/119c6abe7bf84782a9184d9ecb0d6a8a436bd52c/tests/test_tickets.py#L177-L201) · [Code and demo sign-in](https://github.com/dkupratis-debug/ticket-triage-service#try-it-live)

<a href="https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" srcset="assets/ticket-triage-featured-replay.gif" />
    <img src="assets/ticket-triage-featured-still.webp" alt="Still of a fictional missing-invoices ticket. Rules suggest Billing and Urgent. The agent sets How-to and Low, and both corrections survive the rerun." width="820" />
  </picture>
</a>

**What did the customer ask for?** In a second fictional example, the customer marks a typo **Urgent**. A rule suggests **Low**. An agent picks **High**. When triage runs again, the ticket stays **High** and the original **Urgent** request is still on record. [Read the test](https://github.com/dkupratis-debug/ticket-triage-service/blob/5a61969cb1eb6ef631dccbd27f8a20853c79fbdf/tests/test_tickets.py#L135-L173).

<a href="https://github.com/dkupratis-debug/ticket-triage-service/blob/5a61969cb1eb6ef631dccbd27f8a20853c79fbdf/tests/test_tickets.py#L135-L173">
  <picture>
    <source media="(max-width: 620px)" srcset="assets/priority-run-mobile.svg" />
    <img src="assets/priority-run.svg" width="900" alt="A sample ticket passes three signals. The customer requested Urgent, the rule suggested Low and the agent selected High. Rerunning triage keeps High and preserves the original request." />
  </picture>
</a>

### Status Monitor

In this [monitoring example](https://dkupratis-debug.github.io/status-monitor/#example), one successful request gives **100% observed uptime** and **0.35% coverage** for the day. The other 287 five-minute periods tell us nothing.

**[Limited output test](https://github.com/dkupratis-debug/status-monitor/blob/678222a97a6af6a8c7250375b86f21d720609a23/tests/test_internal.py#L106-L131)** · The scheduled check returns three counts and leaves out the monitored URLs.

<a href="https://dkupratis-debug.github.io/status-monitor/#example">
  <picture>
    <source media="(max-width: 620px)" srcset="assets/status-window-mobile.svg" />
    <img src="assets/status-window.svg" width="900" alt="Animated diagram: one successful check shows 100% observed uptime and 0.35% coverage, leaving 287 periods unknown." />
  </picture>
</a>

One PostgreSQL query calculates the dashboard counts. The API timer and scheduled workflow take the same [PostgreSQL advisory lock](https://github.com/dkupratis-debug/status-monitor/blob/678222a97a6af6a8c7250375b86f21d720609a23/src/status_monitor/checker.py#L221-L239) before checking which monitors are due. This keeps overlapping runs from counting a failure twice. When the service wakes up, it records one current check per due monitor and leaves missed periods empty.

[Compare incident rules](https://dkupratis-debug.github.io/status-monitor/#simulate?scenario=outage&step=2&threshold=2) · [Live dashboard](https://dkupratis-debug.github.io/status-monitor/) · [PostgreSQL tests](https://github.com/dkupratis-debug/status-monitor/blob/1ff9a52dd68534a3b2a5d7cf12dd074c69d70bba/tests/test_status.py#L351-L395) · [Code and setup](https://github.com/dkupratis-debug/status-monitor)

<details>
<summary>Watch the dashboard replay</summary>

<picture>
  <source media="(prefers-reduced-motion: no-preference)" srcset="assets/status-monitor-replay.gif" />
  <img src="assets/status-monitor.png" alt="Still of the Status Monitor dashboard with 24-hour and 7-day uptime, recent checks, and the last recorded check." width="660" />
</picture>

</details>

### Invoice Reconciliation

Compare a source CSV with a ledger export in the browser. The sample shows **2 matches and 5 invoices to review** across missing records, a duplicate, and amount or currency mismatches. Select **Include matches** to see all seven rows.

<p align="center">
  <a href="https://dkupratis-debug.github.io/invoice-reconciliation/">
    <picture>
      <source media="(max-width: 620px)" srcset="assets/invoice-check-mobile.svg" />
      <img src="assets/invoice-check.svg" width="900" alt="Open the invoice demo. For sample INV-101 the source shows USD 89.03 and the ledger shows USD 89.30, a difference of 27 cents." />
    </picture>
  </a>
</p>

**[CSV validation test](https://github.com/dkupratis-debug/invoice-reconciliation/blob/afbbb35e857acd5ae41daf9bfdb8cda5fd59909d/reconcile.test.mjs#L52-L64)** · An invalid row produces a line number without repeating the row in the error.

[Try the sample](https://dkupratis-debug.github.io/invoice-reconciliation/) · [Code](https://github.com/dkupratis-debug/invoice-reconciliation)

<details>
<summary>Watch the invoice review</summary>

<a href="https://dkupratis-debug.github.io/invoice-reconciliation/">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" srcset="assets/invoice-reconciliation-replay.gif" />
    <img src="assets/invoice-reconciliation-still.webp" alt="Still of a fictional invoice comparison showing two matches and five invoices to review." width="500" />
  </picture>
</a>

</details>

### CI Regression Report

Both Chromium runs passed on the same commit. The first ran 12 tests. The second deliberately excluded checkout and ran 9.

[Compare the runs](https://dkupratis-debug.github.io/labs/ci-coverage/) by test ID. Can you get back to 12 and still miss checkout?

- Select **Try 3 new cart tests**. Three fictional cart IDs bring the total to 12. Checkout is still missing.
- Select **What if checkout ran too?** to restore the original checkout IDs instead. All 12 now match.

Both simulations compare test IDs. The lab does not rerun the tests. [Run the Python example](https://dkupratis-debug.github.io/journal/missing-tests/#example).

**[Invalid input test](https://github.com/dkupratis-debug/ci-regression-report/blob/0cea83679d4a8d9724ce233a7760949c4a817bd7/tests/test_ci_regression_report.py#L116-L128)** · An unknown test status stops the report. The error leaves out the test ID.

## Engineering journal

Try each example with Python’s standard library.

- **One Bug, One Test · 01** — [What should survive a triage rerun?](https://dkupratis-debug.github.io/journal/triage-rerun/) · [Try the Python test](https://dkupratis-debug.github.io/journal/triage-rerun/#example)
- [How to Detect Missing Playwright Tests in CI](https://dkupratis-debug.github.io/journal/missing-tests/) · [Compare test IDs](https://dkupratis-debug.github.io/journal/missing-tests/#example)
- [How to Measure Uptime When Checks Go Missing](https://dkupratis-debug.github.io/journal/uptime-gaps/) · [Calculate coverage](https://dkupratis-debug.github.io/journal/uptime-gaps/#example)
- [How to Read Rotating Log Files on Windows with Python](https://dkupratis-debug.github.io/journal/windows-log-rotation/) · [Try log rotation](https://dkupratis-debug.github.io/journal/windows-log-rotation/#example)

[Read the blog](https://dkupratis-debug.github.io/journal/) · [Follow in an RSS reader](https://dkupratis-debug.github.io/dave/#rss)

## Defensive security

These offline Python tools use fictional data. Each example returns exit code 1 when it finds something to review. In [Recovery Review](https://dkupratis-debug.github.io/labs/recovery-review/), you can simulate corrections without changing any files or permissions.

| Project | What the sample reveals | Evidence |
| --- | --- | --- |
| [**Restore Drill**](https://github.com/dkupratis-debug/restore-drill) | Three files went in and three came back. The SHA-256 check flags a changed setting (`read_only=false`), a missing file and an extra one. | [Compare files](https://dkupratis-debug.github.io/labs/recovery-review/#files) · [Reproduction test](https://github.com/dkupratis-debug/restore-drill/blob/main/tests/test_published_example.py) |
| [**Access Review Diff**](https://github.com/dkupratis-debug/access-review-diff) | Three changed rows produce four grant differences. The report lists unexpected privileged access first. | [Review access](https://dkupratis-debug.github.io/labs/recovery-review/#access) · [Reproduction test](https://github.com/dkupratis-debug/access-review-diff/blob/main/tests/test_published_example.py) |
| [**MFA Coverage Review**](https://github.com/dkupratis-debug/mfa-coverage-review) | Two of six enabled accounts have confirmed enrollment and enforcement. One administrator needs verification. | [Decision tests](https://github.com/dkupratis-debug/mfa-coverage-review/blob/main/test_review.py) · [Privacy limits](https://github.com/dkupratis-debug/mfa-coverage-review/blob/main/SECURITY.md) |
| [**Certificate Renewal Planner**](https://github.com/dkupratis-debug/certificate-renewal-planner) | One entry expired, two are due and two lack owners. The printable report uses row numbers instead of asset names. | [UTC tests](https://github.com/dkupratis-debug/certificate-renewal-planner/blob/main/test_planner.py) · [Report protections](https://github.com/dkupratis-debug/certificate-renewal-planner/blob/main/test_report.py) |

<details>
<summary>Watch a restore check, an access review and a log spike</summary>

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" srcset="assets/durango-defense-motion.webp" />
    <img src="assets/durango-defense-still.webp" alt="Still of a fictional defensive-security scene: an amber 44-tonner and a teal switcher, with a terminal reading Hash Match, Grants OK, and Spike Flagged." width="700" />
  </picture>
  <br />
  <sub><a href="./assets/durango-defense-motion.webp?raw=true">Replay the Durango animation</a></sub>
</p>

The animation shows a clean baseline. In the [altered restore](https://dkupratis-debug.github.io/#restore-drill) and [changed access export](https://dkupratis-debug.github.io/#access-review-diff), those checks would flag differences.

[Log Watcher](https://github.com/dkupratis-debug/log-watcher) detects error spikes. It releases the file between reads so Windows applications can rotate logs.

</details>

<details>
<summary>More defensive tools</summary>

- [Public Release Check](https://dkupratis-debug.github.io/#public-release-check) flags potential disclosures and reports the rule and location with matched text omitted.
- [Incident Timeline](https://dkupratis-debug.github.io/#incident-timeline) puts incident notes from different time zones in UTC order.
- [Component Policy Review](https://dkupratis-debug.github.io/#component-policy-review) flags new components, version drift, and license mismatches in a dependency inventory.
- [Log Share Export](https://dkupratis-debug.github.io/#log-share-export) summarizes HTTP results by hour while excluding individual request details.

</details>

## Dispatch Board

<p align="center">
  <a href="https://dkupratis-debug.github.io/#labs">
    <img src="assets/durango-express.svg" width="960" alt="Animated steam train crossing a Colorado trestle at twilight." />
  </a>
</p>

**An invoice export times out. A retry succeeds. Would you ship the patch?** Try this [fictional incident](https://dkupratis-debug.github.io/#invoice-export-walkthrough) in two steps.

1. [Trace the incident](https://dkupratis-debug.github.io/labs/incident-timeline/?scenario=invoice-export) across time zones. Find the timeout and the first successful retry.
2. [Review the proposed fix](https://dkupratis-debug.github.io/labs/release-readiness/?scenario=invoice-export) against the staging evidence and export your release decision.

<details>
<summary>Can an API return 200 and lose data? Try the Flask case.</summary>

<p align="center">
  <a href="https://dkupratis-debug.github.io/labs/json-echo/">
    <img src="assets/echo-valley.svg" width="960" alt="When 200 hides a bug. A Durango evening on the Animas River." />
  </a>
</p>

The client sent `false`. The original [Flask handler](https://github.com/dkupratis-debug/FlaskAppEnhanced/blob/d340e7720edb21d273e60724b501c476736c379b/app/__init__.py#L197-L202) returned `{"received": {}}`. Sending `{"ok": false}` worked because the outer object had content.

**What to test** · Check the returned value and its type. Python treats `False` and `0` as equal. [Try both and generate a pytest case](https://dkupratis-debug.github.io/labs/json-echo/).

</details>

[Explore all six labs](https://dkupratis-debug.github.io/#labs)

## Experience

<p align="center">
  <a href="https://dkupratis-debug.github.io/about-david-kupratis/">
    <picture>
      <source media="(max-width: 620px)" srcset="assets/animas-link-mobile.svg" />
      <img src="assets/animas-link.svg" width="900" alt="About Dave Kupratis in Durango, Colorado. Bridge lights reflect in the Animas River below the mountains at dusk." />
    </picture>
  </a>
</p>

I bring about 22 years in IT and an MBA. I’m based in Durango, Colorado and open to software engineering, support engineering, and QA automation roles, including contract work.

- **SoundTraxx, customer support.** I handle 100+ emails and tickets a week across DCC setup, CV programming, installs, repairs, and returns. I’ve built reply templates, knowledge base articles, a QA test setup, and automation scripts.
- **SAP Active Global Support, senior support consultant.** Resolved 50–100 cases a month across SAP ERP (ECC), BusinessObjects, and Basis. Worked with development teams on escalations and root-cause analysis.
- **Medidata, cloud system engineer.** Worked with AWS, Windows Server, and VMware on monitoring, on-call incident response, migrations, and automation.
- **Open Society Foundations, NetSuite lead.** Supported 200+ users and worked on SuiteScript, integrations, workflows, approvals, and reporting.
- **CR8Haven and Cybrary.** Founded CR8Haven LLC and have consulted since 2017 on IT support, Microsoft 365, Google Workspace, and security hardening. Taught cybersecurity and ethical hacking at Cybrary.

## More projects

A short list of repositories that are also linked above.

<details open>
<summary>Show more repositories</summary>

- [Playwright QA Demo](https://github.com/dkupratis-debug/playwright-qa-demo) covers sign-in, inventory, cart, and checkout. [Recorded Chromium CI run, 12 passed](https://github.com/dkupratis-debug/playwright-qa-demo/actions/runs/46774249004).
- [Support QA Toolkit](https://github.com/dkupratis-debug/support-qa-toolkit) turns sample tickets into structured bug reports and explains which severity rule matched.
- [API Test Suite](https://github.com/dkupratis-debug/api-test-suite) runs pytest contract tests against a mocked JSONPlaceholder client by default.
- [FlaskAppEnhanced](https://github.com/dkupratis-debug/FlaskAppEnhanced) demonstrates CSRF protection, rate limits, and security headers in Flask.
- [Log Spike Action](https://github.com/dkupratis-debug/log-spike-action) flags error spikes in CI logs and adds a report to the job summary. [View the v1 release](https://github.com/dkupratis-debug/log-spike-action/releases/tag/v1)
- [November portfolio build log](https://dave-github-portfolio.deed.page/) records the earlier portfolio work.

</details>

## Railroad artwork

<details>
<summary>Ride the Durango line through a ticket review</summary>

<p align="center">
  <a href="https://dkupratis-debug.github.io/#tour-triage/1">
    <picture>
      <source media="(prefers-reduced-motion: no-preference)" srcset="assets/durango-motion.webp" />
      <img src="assets/durango-still.webp" width="900" alt="Still of an amber locomotive passing a Durango station as a fictional ticket review is saved." />
    </picture>
  </a>
  <br />
  <picture>
    <source media="(max-width: 620px) and (prefers-reduced-motion: reduce)" srcset="assets/profile-typing-mobile-still.svg" />
    <source media="(max-width: 620px)" srcset="assets/profile-typing-mobile.svg" />
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/profile-typing-still.svg" />
    <img src="assets/profile-typing.svg" width="475" alt="Animated text typing Python, TypeScript, APIs, and QA automation." />
  </picture>
</p>

</details>

<details>
<summary>View the Colorado locomotive scene and center-cab blueprint</summary>

<p align="center">
  <a href="https://dkupratis-debug.github.io/">
    <picture>
      <source media="(prefers-reduced-motion: no-preference)" srcset="assets/colorado-rail-arrival.webp" />
      <img src="assets/colorado-rail-still.webp" alt="Still of a model switcher locomotive on a Colorado mountain railroad at blue hour." width="720" />
    </picture>
  </a>
  <br />
  <sub><a href="./assets/colorado-rail-arrival.webp?raw=true">Replay the Colorado scene</a> · <a href="https://dkupratis-debug.github.io/#rail-yard">Try the blueprint switch on my site</a></sub>
</p>

<p align="center">
  <img src="assets/switcher.svg" width="680" alt="Animated side view of a center-cab model locomotive, with its trucks and headlight labeled." />
</p>

</details>

<details>
<summary>Watch the dispatch studio animation</summary>

[Open the fox workbench animation](./assets/fox-workbench-motion.webp?raw=true)

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" srcset="assets/dispatch-profile-motion.webp" />
    <img src="assets/dispatch-profile-still.webp" alt="Still of a railroad dispatch studio. Two locomotives arrive in the mountains as a terminal reads Ticket In, Tests Pass, and Route Clear." width="680" />
  </picture>
  <br />
  <sub><a href="./assets/dispatch-profile-motion.webp?raw=true">Replay the dispatch animation</a></sub>
</p>

</details>

[View the animated contribution grid](https://raw.githubusercontent.com/dkupratis-debug/dkupratis-debug/output/github-contribution-grid-snake.svg) · [Dark theme](https://raw.githubusercontent.com/dkupratis-debug/dkupratis-debug/output/github-contribution-grid-snake-dark.svg)


## Profile guide

- **Browse the work** · [Featured projects](#featured-projects) · [Recorded demos](#recorded-demos) · [What changed](#what-changed) · [Project walkthroughs](#project-walkthroughs) · [More projects](#more-projects)
- **Try a case** · [Missing tests](https://dkupratis-debug.github.io/#case-tests) · [Outage timing](https://dkupratis-debug.github.io/#case-outage) · [Unexpected access](https://dkupratis-debug.github.io/#case-access) · [Dispatch board](#dispatch-board)
- **Check the tools** · [Developer stack](#developer-stack) · [Tech stack](#tech-stack) · [Defensive security](#defensive-security)
- **Follow the work** · [Engineering journal](#engineering-journal) · [Project notes](https://dkupratis-debug.github.io/dave/) · [Articles and updates by RSS](https://dkupratis-debug.github.io/dave/feed.xml)
- **Explore Durango** · [Railroad scenes](#railroad-scenes) · [Railroad artwork](#railroad-artwork)
- **About me** · [Experience](#experience) · [Contact](#contact)

## Contact

Portfolio: [dkupratis-debug.github.io](https://dkupratis-debug.github.io/) · LinkedIn: [davidkupratis](https://www.linkedin.com/in/davidkupratis) · [Project notes](https://dkupratis-debug.github.io/dave/) · [RSS feed](https://dkupratis-debug.github.io/dave/feed.xml)

Select **Follow** on [my profile](https://github.com/dkupratis-debug) for project updates.

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/fox-workbench-still.webp" />
    <img src="assets/fox-workbench-motion.webp" width="680" alt="Animation of a fox at a workbench computer. The screen reads Support Lab and Hash Match, with a model train on the shelf." />
  </picture>
</p>
