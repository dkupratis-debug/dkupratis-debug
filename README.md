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

### Software engineer · Python, TypeScript, APIs and QA automation

I’m **[Dave Kupratis](https://dkupratis-debug.github.io/about-david-kupratis/)**. I turn support tickets into regression tests. I draw on [20+ years in IT](#experience) to build Python APIs and TypeScript tools for QA.

**[Follow my work](https://github.com/dkupratis-debug)** for practical Python debugging lessons for support and QA engineers, with runnable tests and clear limitations.

<p align="center">
  <a href="https://dkupratis-debug.github.io/"><strong>Portfolio</strong></a> ·
  <a href="./assets/david-kupratis-project-brief.pdf?raw=true">Project brief (PDF)</a> ·
  <a href="https://www.linkedin.com/in/davidkupratis">LinkedIn</a> ·
  <a href="https://dkupratis-debug.github.io/journal/">Blog</a>
</p>

[Featured projects](#featured-projects) · [More projects](#more-projects) · [Developer stack](#developer-stack) · [All sections](#profile-guide) · [Contact](#contact)

<a name="ticket-triage-service"></a>
<a name="invoice-reconciliation"></a>
<a name="status-monitor"></a>

## Featured projects

[**Ticket Triage Service**](https://github.com/dkupratis-debug/ticket-triage-service) — Rule-based ticket routing; agent corrections survive a rerun.<br />
[Walkthrough](https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1) · [Regression test](https://github.com/dkupratis-debug/ticket-triage-service/blob/119c6abe7bf84782a9184d9ecb0d6a8a436bd52c/tests/test_tickets.py#L177-L201)

[**Invoice Reconciliation**](https://github.com/dkupratis-debug/invoice-reconciliation) — Flags duplicates, missing invoices, and amount or currency differences. Runs fully client-side.<br />
[Live demo](https://dkupratis-debug.github.io/invoice-reconciliation/) · [CSV validation test](https://github.com/dkupratis-debug/invoice-reconciliation/blob/afbbb35e857acd5ae41daf9bfdb8cda5fd59909d/reconcile.test.mjs#L52-L64)

[**Status Monitor**](https://github.com/dkupratis-debug/status-monitor) — Shows check age and overdue results; separates missing checks from failures.<br />
[Live dashboard](https://dkupratis-debug.github.io/status-monitor/) · [Coverage test](https://github.com/dkupratis-debug/status-monitor/blob/678222a97a6af6a8c7250375b86f21d720609a23/tests/test_status.py#L225-L242)

<details>
<summary>Additional tests and implementation notes</summary>

- **Triage:** [Permissions test](https://github.com/dkupratis-debug/ticket-triage-service/blob/56b37d4a32be4ee8fc4bab2e173f425792c71fba/tests/test_auth.py#L122-L171): agents can open tickets; only admins can close them. [Code and demo sign-in](https://github.com/dkupratis-debug/ticket-triage-service#try-it-live).
- **Monitoring:** [Limited output test](https://github.com/dkupratis-debug/status-monitor/blob/678222a97a6af6a8c7250375b86f21d720609a23/tests/test_internal.py#L106-L131) keeps monitored URLs out of the scheduled-check response. [PostgreSQL advisory lock](https://github.com/dkupratis-debug/status-monitor/blob/678222a97a6af6a8c7250375b86f21d720609a23/src/status_monitor/checker.py#L221-L239) · [PostgreSQL tests](https://github.com/dkupratis-debug/status-monitor/blob/1ff9a52dd68534a3b2a5d7cf12dd074c69d70bba/tests/test_status.py#L351-L395) · [Compare incident rules](https://dkupratis-debug.github.io/status-monitor/#simulate?scenario=outage&step=2&threshold=2).

</details>

<a name="from-symptom-to-a-test"></a>
<a name="ci-regression-report"></a>

## More projects

### Testing and automation

- [**Playwright QA Demo**](https://github.com/dkupratis-debug/playwright-qa-demo): practice-store sign-in, inventory, cart and checkout tests. [Recorded Chromium run: 12 passed](https://github.com/dkupratis-debug/playwright-qa-demo/actions/runs/46774249004) | [Checkout test](https://github.com/dkupratis-debug/playwright-qa-demo/blob/2bc10331dbb5084d280331838ef5af502be4007a/tests/test_checkout.py#L40-L77).
- [**CI Regression Report**](https://github.com/dkupratis-debug/ci-regression-report): compares runs by test ID. The recorded example found 3 missing checkout tests. [Compare runs](https://dkupratis-debug.github.io/labs/ci-coverage/) · [Invalid input test](https://github.com/dkupratis-debug/ci-regression-report/blob/0cea83679d4a8d9724ce233a7760949c4a817bd7/tests/test_ci_regression_report.py#L116-L128).
- [**JUnit Triage**](https://github.com/dkupratis-debug/junit-triage): summarizes one JUnit XML run as Markdown or JSON, grouping failures and errors by exception type while omitting raw diagnostic logs.
- [**FlaskAppEnhanced**](https://github.com/dkupratis-debug/FlaskAppEnhanced): Flask scaffold with CSRF protection, rate limits, security headers and regression tests. [JSON lab](https://dkupratis-debug.github.io/labs/json-echo/) · [Original handler](https://github.com/dkupratis-debug/FlaskAppEnhanced/blob/d340e7720edb21d273e60724b501c476736c379b/app/__init__.py#L197-L202) · [Merged fix and tests, PR #118](https://github.com/dkupratis-debug/FlaskAppEnhanced/pull/118).
- [**Support QA Toolkit**](https://github.com/dkupratis-debug/support-qa-toolkit): turns sample tickets into structured bug reports and explains the matching severity rule.
- [**API Test Suite**](https://github.com/dkupratis-debug/api-test-suite): pytest contract tests against a mocked JSONPlaceholder client by default.
- [**Log Watcher**](https://github.com/dkupratis-debug/log-watcher): detects error spikes and releases the file between reads so Windows applications can rotate logs.
- [**Log Spike Action**](https://github.com/dkupratis-debug/log-spike-action): a released GitHub Action that flags error spikes in CI logs and adds a job summary. Use `dkupratis-debug/log-spike-action@v1`. [View the v1 release](https://github.com/dkupratis-debug/log-spike-action/releases/tag/v1).
- [**SLA Breach Radar**](https://github.com/dkupratis-debug/sla-breach-radar): Tracks fictional P1–P4 ticket SLAs and flags breaches on a local dashboard.
  FastAPI + SQLite ticket SLA tracker and escalation monitor with deterministic P1–P4 SLA rules (`24x7` and `business_hours` Mon–Fri UTC), idempotent webhook ingestion, REST API, Markdown shift-handoff export, and a self-contained HTML/CSS/JS dashboard (pytest regression checks and GitHub Actions CI; MIT License).

### Concurrency and retries

- **Protect one workshop slot.** [Workshop Booking](https://github.com/dkupratis-debug/workshop-booking) uses SQLite transactions and a partial unique index to keep at most one active reservation per predefined slot. [Inspect the concurrent HTTP test](https://github.com/dkupratis-debug/workshop-booking/blob/7feddd2d61aefbbc1b4cf546b2bb45a9741f04d5/tests/test_concurrency.py#L93-L139), then [run the local fictional Durango demo](https://github.com/dkupratis-debug/workshop-booking#run-locally). Successful retries keep their reservation ID; cancellation keeps the original record. It demonstrates concurrency and retries, not public booking or authentication.
- [**Webhook Replay Debugger**](https://github.com/dkupratis-debug/webhook-replay-debugger): Signs and verifies fictional webhook deliveries, then inspects idempotency, retries, and the dead-letter queue.
  Strict TypeScript / Node.js 20+ webhook debugger with zero third-party runtime dependencies. Stripe-style timestamped HMAC-SHA256 signing and constant-time verification (`crypto.timingSafeEqual`), configurable replay-window protection, key rotation, idempotency store (`accepted` / `duplicate` / `conflict`), deterministic exponential backoff + jitter retry simulator, dead-letter queue inspect/replay, CLI (`sign`, `verify`, `simulate`, `serve`), and local `127.0.0.1` workbench UI (type checking, build and tests in GitHub Actions CI; MIT License). Fictional demo payloads. [Browser playground](https://dkupratis-debug.github.io/playground/) is a static client-side playground, not a hosted receiver.

<details>
<summary>Show more repositories</summary>

[Defensive tools](#defensive-security) cover restore checks, access, MFA, certificates, incident notes and safe log sharing.

</details>

## What changed?

[Software engineering](https://dkupratis-debug.github.io/software-engineer/) ([projects](https://dkupratis-debug.github.io/#role-software)) · [QA automation](https://dkupratis-debug.github.io/qa-automation/) ([projects](https://dkupratis-debug.github.io/#role-qa)) · [Support engineering](https://dkupratis-debug.github.io/support-engineer/) ([projects](https://dkupratis-debug.github.io/#role-support)) · [Defensive security](https://dkupratis-debug.github.io/cybersecurity/) ([projects](https://dkupratis-debug.github.io/#role-security))

Recorded Chromium runs and fictional cases, available without login.

<details>
<summary>See the three homepage findings and replay the test comparison</summary>

- [Missing checkout tests](https://dkupratis-debug.github.io/#case-tests/result) · [Reproduce the recorded comparison](https://github.com/dkupratis-debug/ci-regression-report/blob/bef981d3384a412dc64123065d3b153e62292c5d/examples/playwright/README.md).
- [Outage timing](https://dkupratis-debug.github.io/#case-outage/result) · [Change the alert threshold](https://dkupratis-debug.github.io/labs/signal-replay/) · [Read the rule](https://github.com/dkupratis-debug/dkupratis-debug.github.io/blob/main/labs/signal-replay/model.mjs).
- [Unexpected owner access](https://dkupratis-debug.github.io/#case-access/result) · [Read the access test](https://github.com/dkupratis-debug/access-review-diff/blob/317438106688aff28ede7a1e24e5621bf261cd86/tests/test_published_example.py#L21-L28).

Alternate diagram of the recorded comparison: [full-size artwork](./assets/checkout-diff.svg?raw=true) · [phone layout](./assets/checkout-diff-mobile.svg?raw=true).

</details>

<a name="tech-stack"></a>

## Developer stack

[Explore the technology stack and code examples](https://dkupratis-debug.github.io/#skills) for the languages, frameworks and delivery tools behind these projects. [Icon credits](assets/stack/NOTICE.txt).

Python, TypeScript, FastAPI, PostgreSQL, and React.

**Support and IT background:** SAP ERP · NetSuite / ERP · AWS · Microsoft 365 · Google Workspace · security hardening

## Project walkthroughs

[Ticket Triage case study](https://dkupratis-debug.github.io/#case-ticket-triage) · [Invoice Reconciliation case study](https://dkupratis-debug.github.io/#case-invoice-reconciliation) · [Status Monitor case study](https://dkupratis-debug.github.io/#case-status-monitor)

Detailed cases live on the website. The [CI comparison walkthrough](https://dkupratis-debug.github.io/labs/ci-coverage/) changes test-ID membership; its simulations do not rerun tests.

## Engineering journal

Try each example with Python’s standard library.

- **One Bug, One Test · 02** — [Can a retry reserve the same slot twice?](https://dkupratis-debug.github.io/journal/booking-retries/)
- **One Bug, One Test · 01** — [What should survive a triage rerun?](https://dkupratis-debug.github.io/journal/triage-rerun/) · [Try the Python test](https://dkupratis-debug.github.io/journal/triage-rerun/#example)
- [How to Detect Missing Playwright Tests in CI](https://dkupratis-debug.github.io/journal/missing-tests/) · [Compare test IDs](https://dkupratis-debug.github.io/journal/missing-tests/#example)
- [How to Measure Uptime When Checks Go Missing](https://dkupratis-debug.github.io/journal/uptime-gaps/) · [Calculate coverage](https://dkupratis-debug.github.io/journal/uptime-gaps/#example)
- [How to Read Rotating Log Files on Windows with Python](https://dkupratis-debug.github.io/journal/windows-log-rotation/) · [Try log rotation](https://dkupratis-debug.github.io/journal/windows-log-rotation/#example)

[Read the blog](https://dkupratis-debug.github.io/journal/) · [Follow in an RSS reader](https://dkupratis-debug.github.io/dave/#rss)

## Header and HTTP review

- [**Email Header Analyzer**](https://github.com/dkupratis-debug/email-header-analyzer): stdlib-only Python CLI for SPF/DKIM/DMARC auth checks, chronological Received hop latency, and spoofing triage, with `--json` and `--strict` modes.
- [**HTTP Security Auditor**](https://github.com/dkupratis-debug/http-security-auditor): Audits HTTP security headers, cookies, HTTPS redirects, and TLS certificate posture.
  Defensive, stdlib-only Python 3.11+ CLI and report generator for auditing HTTP security headers, cookie flags, HTTPS redirect chains, and TLS certificate posture, with deterministic A–F grading, SSRF protection, offline demo profiles, text/JSON/Markdown/HTML/SARIF 2.1.0 output, and `--fail-under` CI gating (`ruff` and `pytest` checks in GitHub Actions CI; MIT License). The live `audit` command can make network requests.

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

</details>

<details>
<summary>More defensive tools</summary>

- [Public Release Check](https://dkupratis-debug.github.io/#public-release-check) flags potential disclosures and reports the rule and location with matched text omitted.
- [Incident Timeline](https://dkupratis-debug.github.io/#incident-timeline) puts incident notes from different time zones in UTC order.
- [Component Policy Review](https://dkupratis-debug.github.io/#component-policy-review) flags new components, version drift, and license mismatches in a dependency inventory.
- [Log Share Export](https://dkupratis-debug.github.io/#log-share-export) summarizes HTTP results by hour while excluding individual request details.

</details>

## Dispatch Board

[Investigate the fictional invoice-export incident](https://dkupratis-debug.github.io/#invoice-export-walkthrough), then [trace the timeout and retry](https://dkupratis-debug.github.io/labs/incident-timeline/?scenario=invoice-export) and [review the proposed fix](https://dkupratis-debug.github.io/labs/release-readiness/?scenario=invoice-export).

[Explore all six labs](https://dkupratis-debug.github.io/#labs)

<details>
<summary>Can an API return 200 and lose data? Try the Flask case.</summary>

<p align="center">
<a href="https://dkupratis-debug.github.io/labs/json-echo/">
<img src="assets/echo-valley.svg" width="960" alt="When 200 hides a bug. A Durango evening on the Animas River." />
</a>
</p>

Illustrated example, not a live API result. [Try the value-and-type checks](https://dkupratis-debug.github.io/labs/json-echo/).

</details>

## Experience

I bring about 22 years in IT and an MBA. I’m based in Durango, Colorado and open to software engineering, support engineering, and QA automation roles, including contract work.

- **SoundTraxx, customer support.** I handle 100+ emails and tickets a week across DCC setup, CV programming, installs, repairs, and returns. I’ve built reply templates, knowledge base articles, a QA test setup, and automation scripts.
- **SAP Active Global Support, senior support consultant.** Resolved 50–100 cases a month across SAP ERP (ECC), BusinessObjects, and Basis. Worked with development teams on escalations and root-cause analysis.
- **Medidata, cloud system engineer.** Worked with AWS, Windows Server, and VMware on monitoring, on-call incident response, migrations, and automation.
- **Open Society Foundations, NetSuite lead.** Supported 200+ users and worked on SuiteScript, integrations, workflows, approvals, and reporting.
- **CR8Haven and Cybrary.** Founded CR8Haven LLC and have consulted since 2017 on IT support, Microsoft 365, Google Workspace, and security hardening. Taught cybersecurity and ethical hacking at Cybrary.

## Recorded demos

<details>
<summary>Watch twenty recorded repository demos</summary>

Recorded repository demos use sample data. Select a clip to open its repository.

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/ticket-triage-service">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/ticket-triage-demo.png" />
          <img src="assets/demos/ticket-triage-demo.gif" width="420" alt="Demo of Ticket Triage Service. The ticket list filters by status, category, and priority. The March invoice ticket shows a suggested billing category and high priority, with Save override and Run triage again." />
        </picture>
        <br />
        <strong>Ticket Triage Service</strong>
      </a>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/invoice-reconciliation">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/invoice-reconciliation-demo.png" />
          <img src="assets/demos/invoice-reconciliation-demo.gif" width="420" alt="Demo of Invoice Reconciliation. A fictional CSV comparison reviews 7 invoice IDs, with 2 matches and 5 to review: an amount difference, a currency difference, a source-only invoice, a duplicate ID, and a ledger-only invoice." />
        </picture>
        <br />
        <strong>Invoice Reconciliation</strong>
      </a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/status-monitor">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/status-monitor-simulator.png" />
          <img src="assets/demos/status-monitor-simulator.gif" width="420" alt="Demo of the Status Monitor incident simulator. An outage and recovery timeline opens an incident after two HTTP 503 checks and resolves it on the following successful check. Rules for one, two, and three failures are compared." />
        </picture>
        <br />
        <strong>Status Monitor</strong>
      </a>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/playwright-qa-demo">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/playwright-checkout-smoke.png" />
          <img src="assets/demos/playwright-checkout-smoke.gif" width="420" alt="Demo of the Playwright checkout smoke test on the Swag Labs practice store. The run shows the inventory, an item added to the cart, checkout information for Jordan Lee, and an order confirmation." />
        </picture>
        <br />
        <strong>Playwright QA Demo</strong>
      </a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/support-qa-toolkit">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/support-qa-toolkit-demo.png" />
          <img src="assets/demos/support-qa-toolkit-demo.gif" width="420" alt="Demo of Support QA Toolkit in a terminal. sqt ticket2bug turns the fictional export-hang ticket into a bug report titled Invoice CSV export spins and never downloads, with High severity under core_action_blocked. sqt triage then summarizes api-morning.log: 12 lines, 8 errors, 1 warning, TimeoutError seven times, and one 5-minute spike." />
        </picture>
        <br />
        <strong>Support QA Toolkit</strong>
      </a>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/log-watcher">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/log-watcher-demo.png" />
          <img src="assets/demos/log-watcher-demo.gif" width="420" alt="Demo of Log Watcher follow mode on a fictional sample.log. Connection refused errors arrive, a spike is flagged at count 3 with baseline median 1.0, then the file is replaced and follow prints worker restarted from the new file." />
        </picture>
        <br />
        <strong>Log Watcher</strong>
      </a>
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/ci-regression-report">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/ci-regression-report-demo.png" />
          <img src="assets/demos/ci-regression-report-demo.gif" width="420" alt="Demo of CI Regression Report in a terminal. The sample comparison prints review required, a new failure, a new skip, tests now passing, one added test, and one removed test, then exits with status 1." />
        </picture>
        <br />
        <strong>CI Regression Report</strong>
      </a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/api-test-suite">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/api-test-suite-demo.png" />
          <img src="assets/demos/api-test-suite-demo.gif" width="420" alt="Demo of API Test Suite in a terminal. python -m pytest collects 52 items in mocked mode. tests/test_client.py shows four passes, and tests/test_comments.py, tests/test_posts.py, and tests/test_users.py mix mocked passes with skipped live copies. The short summary lists skipped live checks, then the run finishes with 28 passed and 24 skipped in 0.13s." />
        </picture>
        <br />
        <strong>API Test Suite</strong>
      </a>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/log-spike-action">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/log-spike-action-demo.png" />
          <img src="assets/demos/log-spike-action-demo.gif" width="420" alt="Demo of Log Spike Action in a terminal. python -m log_spike --paths examples/logs/api-spike.log prints a Markdown report with 16 error lines, 2 error types, and 1 spike window from 2024-03-01T12:02:00+00:00 to 2024-03-01T12:03:00+00:00: count 12, baseline median 2, reason threshold+multiplier." />
        </picture>
        <br />
        <strong>Log Spike Action</strong>
      </a>
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/junit-triage">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/junit-triage-demo.png" />
          <img src="assets/demos/junit-triage-demo.gif" width="420" alt="Demo of JUnit Triage in a terminal. junit-triage fixtures/synthetic.xml prints a Markdown summary of 1 report, 3 suites and 7 tests: 3 passed, 2 failures, 1 error, 1 skipped and 0 unknown. Failures and errors are grouped by TimeoutError and AssertionError. The same file is then summarized as JSON with those two groups, schema_version 1, and matching summary counts." />
        </picture>
        <br />
        <strong>JUnit Triage</strong>
      </a>
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/email-header-analyzer">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/email-header-analyzer-demo.png" />
          <img src="assets/demos/email-header-analyzer-demo.gif" width="420" alt="Demo of Email Header Analyzer in a terminal. email-header-analyzer samples/spoofed_phish.eml reports SPF fail for example.org and DKIM and DMARC fail for example.net, one hop from unknown.example.net to mx.example.org, and findings including display_name_email_spoof, dkim_fail, dmarc_fail, from_return_path_mismatch, and spf_fail. The verdict is SUSPICIOUS with 5 high-severity findings. The same CLI then analyzes samples/delayed_relay.eml: SPF, DKIM, and DMARC pass for example.com, hop 3 from queue.example.com to relay.example.org is flagged slow at 843s, hop 4 shows 15s clock skew, total transit is 14m 8s, and the verdict is ATTENTION with 2 warnings." />
        </picture>
        <br />
        <strong>Email Header Analyzer</strong>
      </a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/restore-drill">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/restore-drill-demo.png" />
          <img src="assets/demos/restore-drill-demo.gif" width="420" alt="Demo of Restore Drill in a terminal. python -m restore_drill snapshot examples/baseline manifest.json reports 3 files and status created. Verifying the baseline against the manifest reports status match with empty changed, missing, and unexpected lists. Verifying examples/altered reports status different: config/service.conf changed, config/retention.conf missing, and notes/extra.txt unexpected. echo $? prints 1." />
        </picture>
        <br />
        <strong>Restore Drill</strong>
      </a>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/access-review-diff">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/access-review-diff-demo.png" />
          <img src="assets/demos/access-review-diff-demo.gif" width="420" alt="Demo of Access Review Diff in a terminal. python3 -m access_review_diff examples/approved.csv examples/current.csv prints a JSON report: unapproved_privileged_grants lists builder-01 as owner on staging/payments, other_unapproved_grants lists triager-01 as viewer on staging/support, and missing_approved_grants lists builder-01 as maintainer and operator-01 as reader on staging/payments. The first comparison exits 1. Comparing examples/approved.csv with itself prints empty grant lists and exits 0." />
        </picture>
        <br />
        <strong>Access Review Diff</strong>
      </a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/mfa-coverage-review">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/mfa-coverage-review-demo.png" />
          <img src="assets/demos/mfa-coverage-review-demo.gif" width="420" alt="Demo of MFA Coverage Review in a terminal. python3 review.py examples/review.csv --as-of 2026-12-13 prints MFA review on 2026-12-13 UTC, Covered 2/6 (33.33%), Disabled and excluded 1, Admins without confirmed coverage 1, Gap at CSV records 3, Expired at CSV records 5, Exception at CSV records 6, Unknown at CSV records 4, and first actions Check enforcement, Check enrollment, Review exception, and Verify evidence. echo $? prints 1." />
        </picture>
        <br />
        <strong>MFA Coverage Review</strong>
      </a>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/certificate-renewal-planner">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/certificate-renewal-planner-demo.png" />
          <img src="assets/demos/certificate-renewal-planner-demo.gif" width="420" alt="Demo of Certificate Renewal Planner in a terminal. python planner.py examples/inventory.csv --as-of 2026-12-13T12:00:00Z prints Renewal plan at 2026-12-13T12:00:00Z with Expired 1, Renew now 2, Next 7 days 1, Later 1, and Missing owner 2. The worklist shows record 2 expired, records 6 and 3 due, record 4 upcoming, and record 5 later, with missing owners on records 6 and 4. echo $? prints 1." />
        </picture>
        <br />
        <strong>Certificate Renewal Planner</strong>
      </a>
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/workshop-booking">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/workshop-booking-demo.png" />
          <img src="assets/demos/workshop-booking-demo.gif" width="420" alt="Demo of Workshop Booking running locally. Avery reserves Wednesday, December 23, 9:00 AM – 10:00 AM and the receipt shows Reservation confirmed, HTTP 201. Retrying the same request returns Replay: same reservation, HTTP 200, with the original reservation ID. After cancellation, retrying the cancelled booking returns Replay: still cancelled, HTTP 200. Avery and Jordan then send competing requests for one slot: Avery receives HTTP 201 Reservation confirmed and Jordan receives HTTP 409 Request not accepted because the slot is already reserved." />
        </picture>
        <br />
        <strong>Workshop Booking</strong>
      </a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/FlaskAppEnhanced">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/flaskappenhanced-demo.png" />
          <img src="assets/demos/flaskappenhanced-demo.gif" width="420" alt="Demo of FlaskAppEnhanced on the local development server. The home page shows Status Running, with links to /health, /launch, /learn, and /learn-lab. /health returns JSON with status ok. The Learning Dashboard checks Read README.md, then switches from Beginner (Track A) to Intermediate (Track B). The Interactive Learning Lab runs First PR flow: Step 1 of 3 creates branch docs/my-first-change, Step 2 of 3 commits Improve intro wording, with progress at 33% then 67%. The sample form is filled with Ada and shows Thanks, Ada. The Launchpad lists New Learners, Interactive Demo, Contribute, Community, Quality and Security, and Automation." />
        </picture>
        <br />
        <strong>FlaskAppEnhanced</strong>
      </a>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/sla-breach-radar">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/sla-breach-radar-demo.png" />
          <img src="assets/demos/sla-breach-radar-demo.gif" width="420" alt="Demo of SLA Breach Radar on the local FastAPI dashboard with fictional tickets. The empty queue shows 0 tickets, then Seed Sample Tickets loads 10 tickets: 2 breached, 2 at risk, 4 on track, and 2 met. The At risk filter shows NW-1002 and CR-2044. The P4 filter shows TT-5202 breached and AW-4102 met. Searching Northwind shows NW-1001 still breached and NW-1002 on track after a response, with counts 2 breached, 1 at risk, 5 on track, and 2 met. A webhook creates NW-1003, bringing the total to 11. Export Markdown opens the shift-handoff report with counts by SLA status and priority." />
        </picture>
        <br />
        <strong>SLA Breach Radar</strong>
      </a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/http-security-auditor">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/http-security-auditor-demo.png" />
          <img src="assets/demos/http-security-auditor-demo.gif" width="420" alt="Demo of HTTP Security Auditor using the offline hardened, legacy, and misconfigured profiles. demo --help lists those profiles and text, json, markdown, html, and sarif formats. The hardened profile scores 100/100 Grade A with informational TLS notes. The legacy profile scores 0/100 Grade F with 18 findings, including TLS older than 1.2, a session cookie missing Secure, a certificate expiring within 30 days, and a non-permanent HTTP to HTTPS redirect. The misconfigured profile scores 0/100 Grade F with 15 findings, including missing HTTPS, SameSite=None without Secure, and wildcard CSP. The CLI writes hardened.html, legacy.md, and misconfigured.sarif, then shows the hardened HTML report, the misconfigured SARIF 2.1.0 report, --fail-under gating with exit 0 for hardened A and exit 1 for misconfigured F, and the legacy Markdown report." />
        </picture>
        <br />
        <strong>HTTP Security Auditor</strong>
      </a>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/dkupratis-debug/webhook-replay-debugger">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/demos/posters/webhook-replay-debugger-demo.png" />
          <img src="assets/demos/webhook-replay-debugger-demo.gif" width="420" alt="Demo of Webhook Replay Debugger. The CLI signs a fictional invoice.paid payload with whsec_demo_fictional_primary, and verify prints valid. The local workbench starts with no events, then Sign and POST /webhook accepts evt_demo_workbench_001 with HTTP 200 accepted. A replay returns HTTP 200 duplicate, and a changed payload returns HTTP 409 conflict. A simulated 503 for evt_demo_retry_503 exhausts retries into the dead-letter queue with reason max_attempts_exhausted. Replaying that entry returns HTTP 200 accepted, marks the event delivered after 6 attempts, and empties the DLQ. The CLI simulate flaky-503-recovery scenario passes after HTTP 503, HTTP 429, and a later HTTP 200." />
        </picture>
        <br />
        <strong>Webhook Replay Debugger</strong>
      </a>
    </td>
  </tr>
</table>

</details>

<details>
<summary>View the ticket replay and original-priority diagram</summary>

Alternate fictional triage illustration: [open the animated replay](./assets/ticket-triage-featured-replay.gif?raw=true) · [view the still](./assets/ticket-triage-featured-still.webp?raw=true).

<p align="center">
<a href="https://github.com/dkupratis-debug/ticket-triage-service/blob/5a61969cb1eb6ef631dccbd27f8a20853c79fbdf/tests/test_tickets.py#L135-L173">
<picture>
    <source media="(max-width: 620px)" srcset="assets/priority-run-mobile.svg" />
    <img src="assets/priority-run.svg" width="900" alt="A sample ticket passes three signals. The customer requested Urgent, the rule suggested Low and the agent selected High. Rerunning triage keeps High and preserves the original request." />
  </picture>
</a>
</p>

Fictional tickets illustrating the [rerun test](https://github.com/dkupratis-debug/ticket-triage-service/blob/119c6abe7bf84782a9184d9ecb0d6a8a436bd52c/tests/test_tickets.py#L177-L201) and [original-priority test](https://github.com/dkupratis-debug/ticket-triage-service/blob/5a61969cb1eb6ef631dccbd27f8a20853c79fbdf/tests/test_tickets.py#L135-L173).

</details>

<details>
<summary>Watch the invoice review</summary>

Alternate fictional invoice illustration: [open the animated replay](./assets/invoice-reconciliation-replay.gif?raw=true) · [view the still](./assets/invoice-reconciliation-still.webp?raw=true).

<p align="center">
<a href="https://dkupratis-debug.github.io/invoice-reconciliation/">
<picture>
      <source media="(max-width: 620px)" srcset="assets/invoice-check-mobile.svg" />
      <img src="assets/invoice-check.svg" width="900" alt="Open the invoice demo. For sample INV-101 the source shows USD 89.03 and the ledger shows USD 89.30, a difference of 27 cents." />
    </picture>
</a>
</p>

Fictional invoice sample; the figures illustrate the supplied demo data.

</details>

<details>
<summary>Watch the dashboard replay</summary>

Alternate illustrative dashboard capture: [open the animated replay](./assets/status-monitor-replay.gif?raw=true) · [view the still](./assets/status-monitor.png?raw=true).

<p align="center">
<a href="https://dkupratis-debug.github.io/status-monitor/#example">
<picture>
    <source media="(max-width: 620px)" srcset="assets/status-window-mobile.svg" />
      <img src="assets/status-window.svg" width="900" alt="Animated diagram: one successful check shows 100% observed uptime and 0.35% coverage, leaving 287 periods unknown." />
  </picture>
</a>
</p>

Illustrative dashboard and coverage diagram, not current service health.

</details>

<details>
<summary>Follow the debugging route</summary>

<p align="center">
<a href="https://dkupratis-debug.github.io/labs/json-echo/">
<picture>
      <source media="(max-width: 1200px)" srcset="assets/debug-route-mobile.svg" />
      <img src="assets/debug-route.svg" alt="A debugging route: reproduce a JSON value bug, protect value and type with a regression test, and verify the merged fix and CI. Durango-inspired railway with three stops." />
    </picture>
</a>
</p>

Illustration of the [merged JSON fix](https://github.com/dkupratis-debug/FlaskAppEnhanced/pull/118), not a live test result.

</details>

<a name="railroad-scenes"></a>

## Railroad artwork

<details>
<summary>Ride the Durango line through a ticket review</summary>

<p align="center">
<a href="https://dkupratis-debug.github.io/#tour-triage/1">
<picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/durango-still.webp" />
    <img src="assets/durango-motion.webp" width="900" alt="Animation of an amber locomotive passing a Durango station." />
  </picture>
</a>
</p>

<p align="center">
<picture>
    <source media="(max-width: 620px) and (prefers-reduced-motion: reduce)" srcset="assets/profile-typing-mobile-still.svg" />
    <source media="(max-width: 620px)" srcset="assets/profile-typing-mobile.svg" />
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/profile-typing-still.svg" />
    <img src="assets/profile-typing.svg" width="475" alt="Animated text typing Python, TypeScript, APIs, and QA automation." />
  </picture>
</p>

Decorative railroad scene and animated technology label.

</details>

<details>
<summary>View the Colorado locomotive scene and center-cab blueprint</summary>

<p align="center">
<a href="https://dkupratis-debug.github.io/">
<picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/colorado-rail-still.webp" />
    <img src="assets/colorado-rail-arrival.webp" width="720" alt="Animation of a model switcher arriving on a Colorado mountain railroad at blue hour." />
  </picture>
</a>
</p>

<p align="center">
<img src="assets/switcher.svg" width="680" alt="Animated side view of a center-cab model locomotive, with its trucks and headlight labeled." />
</p>

[Replay the Colorado scene](./assets/colorado-rail-arrival.webp?raw=true) · [Try the blueprint switch](https://dkupratis-debug.github.io/#rail-yard).

</details>

<details>
<summary>Watch the dispatch studio animation</summary>

<p align="center">
<picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/dispatch-profile-still.webp" />
    <img src="assets/dispatch-profile-motion.webp" width="680" alt="Animation of a railroad dispatch studio. Two locomotives arrive in the mountains as a terminal reads Ticket In, Tests Pass, and Route Clear." />
  </picture>
</p>

Fictional display; the terminal labels do not report live checks. [Replay the dispatch animation](./assets/dispatch-profile-motion.webp?raw=true).

</details>

<details>
<summary>Watch the train cross the trestle</summary>

<p align="center">
<a href="https://dkupratis-debug.github.io/#labs">
<img src="assets/durango-express.svg" width="960" alt="Animated steam train crossing a Colorado trestle at twilight." />
</a>
</p>

</details>

<details>
<summary>View the Animas River and fox workbench</summary>

<p align="center">
<a href="https://dkupratis-debug.github.io/about-david-kupratis/">
<picture>
      <source media="(max-width: 620px)" srcset="assets/animas-link-mobile.svg" />
      <img src="assets/animas-link.svg" width="900" alt="About Dave Kupratis in Durango, Colorado. Bridge lights reflect in the Animas River below the mountains at dusk." />
    </picture>
</a>
</p>

<p align="center">
<picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/fox-workbench-still.webp" />
    <img src="assets/fox-workbench-motion.webp" width="680" alt="Animation of a fox at a workbench computer. The screen reads Support Lab and Hash Match, with a model train on the shelf." />
  </picture>
</p>

Illustrative Durango scenes. [Open the fox workbench animation](./assets/fox-workbench-motion.webp?raw=true).

</details>

[View the animated contribution grid](https://raw.githubusercontent.com/dkupratis-debug/dkupratis-debug/output/github-contribution-grid-snake.svg) · [Dark theme](https://raw.githubusercontent.com/dkupratis-debug/dkupratis-debug/output/github-contribution-grid-snake-dark.svg)

## Profile guide

- **Work** · [Featured projects](#featured-projects) · [More projects](#more-projects) · [What changed](#what-changed) · [Project walkthroughs](#project-walkthroughs)
- **Evidence** · [Developer stack](#developer-stack) · [Engineering journal](#engineering-journal) · [Header and HTTP review](#header-and-http-review) · [Defensive security](#defensive-security) · [Dispatch Board](#dispatch-board)
- **Cases** · [Missing tests](https://dkupratis-debug.github.io/#case-tests) · [Outage timing](https://dkupratis-debug.github.io/#case-outage) · [Unexpected access](https://dkupratis-debug.github.io/#case-access)
- **Optional galleries** · [Recorded demos](#recorded-demos) · [Railroad artwork](#railroad-artwork)
- **About me** · [Experience](#experience) · [Contact](#contact)

## Contact

Portfolio: [dkupratis-debug.github.io](https://dkupratis-debug.github.io/) · LinkedIn: [davidkupratis](https://www.linkedin.com/in/davidkupratis) · [Project notes](https://dkupratis-debug.github.io/dave/) · [RSS feed](https://dkupratis-debug.github.io/dave/feed.xml)
