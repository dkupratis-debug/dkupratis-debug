<h1 align="center">David Kupratis</h1>

<p align="center">
  <strong>From support tickets to verified fixes.</strong><br />
  I build Python and TypeScript tools to trace outages and catch gaps in automated tests.
</p>

<p align="center">
  <a href="https://dkupratis-debug.github.io/">Portfolio</a> ·
  <a href="https://dkupratis-debug.github.io/labs/signal-replay/">Replay an outage</a> ·
  <a href="./assets/david-kupratis-project-brief.pdf?raw=true">Project brief (PDF)</a> ·
  <a href="https://www.linkedin.com/in/davidkupratis">LinkedIn</a>
</p>

<p align="center">
  <a href="https://dkupratis-debug.github.io/#labs">
    <img src="assets/durango-express.svg" width="960" alt="Explore the Dispatch Board labs. An illustrated steam train crosses a Colorado trestle at twilight." />
  </a>
</p>

I work in model railroad support in Durango, Colorado. Whether I’m troubleshooting a sound decoder or a failed export, I want to know **what changed, how to reproduce it, and which test would catch it next time**.

## Dispatch Board

Try a lab in your browser. Each starts with sample data and needs no sign-in.

| Open a lab | What to try |
| --- | --- |
| [**Signal Replay**](https://dkupratis-debug.github.io/labs/signal-replay/) | Move the fictional outage replay to 09:05 UTC. Raise the threshold from two failures to three and see how the decision changes. |
| [**CI Coverage Diff**](https://dkupratis-debug.github.io/labs/ci-coverage/) | Both recorded Chromium runs passed. Find the **three missing checkout tests** or compare your own test lists. |
| [**Incident Log Explorer**](https://dkupratis-debug.github.io/labs/incident-timeline/?scenario=invoice-export) | Trace a fictional invoice export across time zones. Find the timeout and the successful retry. |
| [**Release Readiness**](https://dkupratis-debug.github.io/labs/release-readiness/?scenario=invoice-export) | Review the staging evidence for the proposed patch and export your release decision. |

[Follow the invoice incident across both labs](https://dkupratis-debug.github.io/#invoice-export-walkthrough) · [Browse the defensive tools](#defensive-security)

## Featured projects

### Ticket Triage Service

**Does a person’s correction survive a rerun?** This FastAPI regression test follows a fictional ticket about missing invoices.

| Step | Category / priority |
| --- | --- |
| Rule suggestion | Billing / Urgent |
| Agent correction | How-to / Low |
| After rerunning triage | **How-to / Low** |

The regression test checks both corrected fields and the agent’s recorded reason.

[Walkthrough (no login)](https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1) · [Case study](https://dkupratis-debug.github.io/#case-ticket-triage) · [Regression test](https://github.com/dkupratis-debug/ticket-triage-service/blob/119c6abe7bf84782a9184d9ecb0d6a8a436bd52c/tests/test_tickets.py#L177-L201) · [Code and demo sign-in](https://github.com/dkupratis-debug/ticket-triage-service#try-it-live)

<details>
<summary>Watch the Ticket Triage replay</summary>

<a href="https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" srcset="assets/ticket-triage-featured-replay.gif" />
    <img src="assets/ticket-triage-featured-still.webp" alt="Fictional missing-invoices ticket. The rules suggest Billing and Urgent. The agent sets How-to and Low, and both corrections survive the rerun." width="820" />
  </picture>
</a>

</details>

### Invoice Reconciliation

Compare a source CSV with a ledger export in the browser. The sample shows **2 matches and 5 invoices to review** across missing records, a duplicate, and amount or currency mismatches. Select **Include matches** to see all seven rows.

[Try the sample](https://dkupratis-debug.github.io/invoice-reconciliation/) · [Code](https://github.com/dkupratis-debug/invoice-reconciliation)

<a href="https://dkupratis-debug.github.io/invoice-reconciliation/">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" srcset="assets/invoice-reconciliation-replay.gif" />
    <img src="assets/invoice-reconciliation-still.webp" alt="Fictional invoice comparison. Selecting Include matches displays all seven invoice IDs, with two matches and five to review." width="500" />
  </picture>
</a>

### CI Regression Report

Two Chromium runs used the same commit. The second deliberately left out checkout. My Python tool compared test IDs and flagged the missing order completion, first name, and postal code checks.

```text
Baseline     12/12 passed
Candidate      9/9 passed
Report       3 checkout checks missing
```

[Compare these runs in your browser](https://dkupratis-debug.github.io/labs/ci-coverage/) · [Reproduce the recorded comparison](https://github.com/dkupratis-debug/ci-regression-report/blob/bef981d3384a412dc64123065d3b153e62292c5d/examples/playwright/README.md) · [Code](https://github.com/dkupratis-debug/ci-regression-report)

### Status Monitor

The dashboard compares **24-hour and 7-day uptime**, shows the last recorded HTTP check, and marks overdue checks.

[Try the outage simulator](https://dkupratis-debug.github.io/labs/signal-replay/) · [Live dashboard](https://dkupratis-debug.github.io/status-monitor/) · [Case study](https://dkupratis-debug.github.io/#case-status-monitor) · [Frontend tests](https://github.com/dkupratis-debug/status-monitor/blob/ee6e8d168552a408bbe2edd93e6a2c7c47192f4d/web/src/App.test.tsx#L107-L233) · [Code](https://github.com/dkupratis-debug/status-monitor)

<details>
<summary>Show the Status Monitor preview</summary>

<picture>
  <source media="(prefers-reduced-motion: no-preference)" srcset="assets/status-monitor-replay.gif" />
  <img src="assets/status-monitor.png" alt="Status Monitor dashboard with 24-hour and 7-day uptime, recent check history, and the last recorded check." width="660" />
</picture>

</details>

## Defensive security

The Durango Defense Lab animation illustrates three fictional checks from my defensive tooling.

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" srcset="assets/durango-defense-motion.webp" />
    <img src="assets/durango-defense-still.webp" alt="In a fictional defensive-security demo, an amber 44-tonner and a teal switcher cross a Colorado rail scene. The terminal types Hash Match, Grants OK, and Spike Flagged." width="700" />
  </picture>
  <br />
  <sub><a href="./assets/durango-defense-motion.webp?raw=true">Replay the Durango animation</a></sub>
</p>

- **Hash match.** [Restore Drill](https://dkupratis-debug.github.io/#restore-drill) checks restored files against a SHA-256 manifest and reports discrepancies.
- **Grants OK.** [Access Review Diff](https://dkupratis-debug.github.io/#access-review-diff) compares approved and current grants and flags unexpected privileges.
- **Spike flagged.** [log-watcher](https://github.com/dkupratis-debug/log-watcher) reads growing log files, flags error-rate spikes and repeated errors, and reports results in text or JSON.

<details>
<summary>More defensive tools</summary>

- [Public Release Check](https://dkupratis-debug.github.io/#public-release-check) flags potential disclosures and reports the rule and location with matched text omitted.
- [Incident Timeline](https://dkupratis-debug.github.io/#incident-timeline) puts incident notes from different time zones in UTC order.
- [Component Policy Review](https://dkupratis-debug.github.io/#component-policy-review) flags new components, version drift, and license mismatches in a dependency inventory.
- [Log Share Export](https://dkupratis-debug.github.io/#log-share-export) summarizes HTTP results by hour while excluding individual request details.

</details>

## Experience

I bring about 22 years in IT and an MBA. I’m based in Durango, Colorado and open to software engineering, support engineering, and QA automation roles, including contract work.

- **SoundTraxx, customer support.** I handle 100+ emails and tickets a week across DCC setup, CV programming, installs, repairs, and returns. I’ve built reply templates, knowledge base articles, a QA test setup, and automation scripts.
- **SAP Active Global Support, senior support consultant.** Resolved 50–100 cases a month across SAP ERP (ECC), BusinessObjects, and Basis. Worked with development teams on escalations and root-cause analysis.
- **Medidata, cloud system engineer.** Worked with AWS, Windows Server, and VMware on monitoring, on-call incident response, migrations, and automation.
- **Open Society Foundations, NetSuite lead.** Supported 200+ users and worked on SuiteScript, integrations, workflows, approvals, and reporting.
- **CR8Haven and Cybrary.** Founded CR8Haven LLC and have consulted since 2017 on IT support, Microsoft 365, Google Workspace, and security hardening. Taught cybersecurity and ethical hacking at Cybrary.

## Tech stack

<p>
  <strong>Build</strong><br />
  <img src="https://img.shields.io/badge/Python-28628F?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/TypeScript-235A97?style=flat-square&amp;logo=typescript&amp;logoColor=white" alt="TypeScript" />
  <img src="https://img.shields.io/badge/React-1F536C?style=flat-square&amp;logo=react&amp;logoColor=white" alt="React" />
  <img src="https://img.shields.io/badge/FastAPI-006A5E?style=flat-square&amp;logo=fastapi&amp;logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Flask-313857?style=flat-square&amp;logo=flask&amp;logoColor=white" alt="Flask" />
  <img src="https://img.shields.io/badge/PostgreSQL-2C567B?style=flat-square&amp;logo=postgresql&amp;logoColor=white" alt="PostgreSQL" />
</p>

<p>
  <strong>Test</strong><br />
  <img src="https://img.shields.io/badge/pytest-3B5E79?style=flat-square&amp;logo=pytest&amp;logoColor=white" alt="pytest" />
  <img src="https://img.shields.io/badge/Playwright-38705B?style=flat-square&amp;logo=playwright&amp;logoColor=white" alt="Playwright" />
</p>

<p>
  <strong>Deliver</strong><br />
  <img src="https://img.shields.io/badge/Docker-145B96?style=flat-square&amp;logo=docker&amp;logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/GitHub%20Actions-43539B?style=flat-square&amp;logo=githubactions&amp;logoColor=white" alt="GitHub Actions" />
  <img src="https://img.shields.io/badge/Linux-6D5525?style=flat-square&amp;logo=linux&amp;logoColor=white" alt="Linux" />
</p>

## More projects

<details>
<summary>Show more repositories</summary>

- [Playwright QA Demo](https://github.com/dkupratis-debug/playwright-qa-demo) covers sign-in, inventory, cart, and checkout. [Recorded Chromium CI run, 12 passed](https://github.com/dkupratis-debug/playwright-qa-demo/actions/runs/46774249004).
- [Support QA Toolkit](https://github.com/dkupratis-debug/support-qa-toolkit) turns sample tickets into structured bug reports and explains which severity rule matched.
- [API Test Suite](https://github.com/dkupratis-debug/api-test-suite) runs pytest contract tests against a mocked JSONPlaceholder client by default.
- [FlaskAppEnhanced](https://github.com/dkupratis-debug/FlaskAppEnhanced) demonstrates CSRF protection, rate limits, and security headers in Flask.
- [Log Spike Action](https://github.com/dkupratis-debug/log-spike-action) is a work in progress for flagging error spikes in CI logs.
- [November portfolio build log](https://dave-github-portfolio.deed.page/) records the earlier portfolio work.

</details>

## Railroad artwork

<details>
<summary>View the Colorado locomotive scene and center-cab blueprint</summary>

<p align="center">
  <a href="https://dkupratis-debug.github.io/">
    <picture>
      <source media="(prefers-reduced-motion: no-preference)" srcset="assets/colorado-rail-arrival.webp" />
      <img src="assets/colorado-rail-still.webp" alt="Illustration of a model switcher locomotive on a Colorado mountain railroad at blue hour" width="720" />
    </picture>
  </a>
  <br />
  <sub><a href="./assets/colorado-rail-arrival.webp?raw=true">Replay the Colorado scene</a> · <a href="https://dkupratis-debug.github.io/">Try the blueprint switch on my site</a></sub>
</p>

<p align="center">
  <img src="assets/switcher.svg" width="680" alt="Animated side view of a center-cab model locomotive, with its trucks and headlight labeled" />
</p>

</details>

<details>
<summary>Watch the dispatch studio animation</summary>

[Open the fox workbench animation](./assets/fox-workbench-motion.webp?raw=true)

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" srcset="assets/dispatch-profile-motion.webp" />
    <img src="assets/dispatch-profile-still.webp" alt="Illustrated railroad dispatch studio. Two locomotives arrive in the mountains as a simulated terminal reads Ticket In, Tests Pass, and Route Clear." width="680" />
  </picture>
  <br />
  <sub><a href="./assets/dispatch-profile-motion.webp?raw=true">Replay the dispatch animation</a></sub>
</p>

</details>

<details>
<summary>Show the GitHub contribution animation</summary>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/dkupratis-debug/dkupratis-debug/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/dkupratis-debug/dkupratis-debug/output/github-contribution-grid-snake.svg" />
    <img alt="GitHub contribution grid snake animation" src="https://raw.githubusercontent.com/dkupratis-debug/dkupratis-debug/output/github-contribution-grid-snake.svg" />
  </picture>
</p>

</details>
