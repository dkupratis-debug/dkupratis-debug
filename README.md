<h1 align="center"><samp>David Kupratis</samp></h1>

<p align="center">
  <strong>I build Python and TypeScript tools for support workflows, data reconciliation, and automated testing.</strong>
</p>

<p align="center">
  <strong><a href="https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1">Try Ticket Triage</a></strong>
  · <strong><a href="https://dkupratis-debug.github.io/invoice-reconciliation/">Try Invoice Reconciliation</a></strong>
  · <strong><a href="./assets/david-kupratis-project-brief.pdf?raw=true">Download project brief (PDF)</a></strong>
</p>

<p align="center">
  <a href="https://dkupratis-debug.github.io/"><img src="https://img.shields.io/badge/Portfolio-3E55A0?style=for-the-badge&amp;logo=githubpages&amp;logoColor=white" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/davidkupratis"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="LinkedIn" /></a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" srcset="assets/durango-defense-motion.webp" />
    <img src="assets/durango-defense-still.webp" alt="In a fictional defensive-security demo, an amber 44-tonner and a teal switcher cross a Colorado rail scene. The terminal types Hash Match, Grants OK, and Spike Flagged." width="854" />
  </picture>
  <br />
  <sub><a href="./assets/durango-defense-motion.webp?raw=true">Open the Durango animation</a> · <a href="https://dkupratis-debug.github.io/#restore-drill">Restore Drill</a> · <a href="https://dkupratis-debug.github.io/#access-review-diff">Access Review Diff</a> · <a href="https://github.com/dkupratis-debug/log-watcher">log-watcher</a></sub>
</p>

## Featured projects

### Ticket Triage Service

In the fictional missing-invoices case, the rules suggest **Billing** and **Urgent**. The agent sets **How-to** and **Low**, then reruns triage to confirm the correction holds.

[Try the walkthrough without signing in](https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1) · [Read the case study](https://dkupratis-debug.github.io/#case-ticket-triage) · [Read the regression test](https://github.com/dkupratis-debug/ticket-triage-service/blob/119c6abe7bf84782a9184d9ecb0d6a8a436bd52c/tests/test_tickets.py#L177-L201)

<a href="https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" srcset="assets/ticket-triage-featured-replay.gif" />
    <img src="assets/ticket-triage-featured-still.webp" alt="Fictional missing-invoices ticket. The rules suggest Billing and Urgent. The agent sets How-to and Low, and both corrections survive the rerun." width="820" />
  </picture>
</a>

[Sign in to the live demo](https://dkupratis-debug.github.io/ticket-triage-service/) · [Demo credentials](https://github.com/dkupratis-debug/ticket-triage-service#try-it-live) · [Code](https://github.com/dkupratis-debug/ticket-triage-service)

### Invoice Reconciliation

Compare source and ledger CSVs in the browser. The fictional sample shows **2 matches and 5 invoices needing review**, including amount and currency mismatches, missing records, and a duplicate. Select **Include matches** to reveal the two matching rows.

[Try the sample data](https://dkupratis-debug.github.io/invoice-reconciliation/) · [Code](https://github.com/dkupratis-debug/invoice-reconciliation)

<a href="https://dkupratis-debug.github.io/invoice-reconciliation/">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" srcset="assets/invoice-reconciliation-replay.gif" />
    <img src="assets/invoice-reconciliation-still.webp" alt="Fictional invoice comparison. Selecting Include matches displays all seven invoice IDs, with two matches and five to review." width="500" />
  </picture>
</a>

### CI Regression Report

Both recorded Playwright runs passed. Comparing test IDs revealed three checks left out of the candidate run, covering checkout completion, required first name, and required postal code.

```text
Baseline     12/12 passed
Candidate      9/9 passed
Review       3 checkout checks missing
```

[See the recorded runs and reproduce the comparison](https://github.com/dkupratis-debug/ci-regression-report/blob/bef981d3384a412dc64123065d3b153e62292c5d/examples/playwright/README.md) · [Code](https://github.com/dkupratis-debug/ci-regression-report)

### Status Monitor

Compare 24-hour and 7-day uptime on a service card and see when the latest result from a scheduled HTTP check was recorded.

[Live status page](https://dkupratis-debug.github.io/status-monitor/) · [Case study](https://dkupratis-debug.github.io/#case-status-monitor) · [Code](https://github.com/dkupratis-debug/status-monitor)

<a href="https://dkupratis-debug.github.io/status-monitor/"><img src="assets/status-monitor.png" alt="Status Monitor screenshot with 24-hour and 7-day uptime and recent check history" width="500" /></a>

[Frontend tests for check times, empty history, and request failures](https://github.com/dkupratis-debug/status-monitor/blob/76792c7d44b6caa6bab58c38ac5a668b53cf9e81/web/src/App.test.tsx#L107-L197)

<details>
<summary>Watch the Status Monitor replay (8 seconds)</summary>

<img src="assets/status-monitor-replay.gif" alt="Fictional status page replay. Read the current health, compare 24-hour and 7-day uptime, and find the Last checked timestamp." width="660" />

</details>

<details>
<summary><strong>Defensive security projects</strong></summary>

These fictional examples show the findings each tool produces.

- [Public Release Check](https://dkupratis-debug.github.io/#public-release-check) flags potential disclosures and reports the rule and location with matched text omitted.
- [Restore Drill](https://dkupratis-debug.github.io/#restore-drill) compares restored files with a SHA-256 manifest and reports discrepancies.
- [Access Review Diff](https://dkupratis-debug.github.io/#access-review-diff) compares approved and current grants and highlights unexpected privileges.
- [Incident Timeline](https://dkupratis-debug.github.io/#incident-timeline) puts incident notes from different time zones in UTC order.
- [Component Policy Review](https://dkupratis-debug.github.io/#component-policy-review) flags new components, version drift, and license mismatches in a dependency inventory.
- [Log Share Export](https://dkupratis-debug.github.io/#log-share-export) summarizes HTTP results by hour while excluding individual request details.
</details>

<details>
<summary><strong>More work</strong></summary>

- [Playwright QA Demo](https://github.com/dkupratis-debug/playwright-qa-demo) — Browser tests for sign-in, inventory, cart, and checkout. [All 12 passed in Chromium CI](https://github.com/dkupratis-debug/playwright-qa-demo/actions/runs/46774249004).
- [Support QA Toolkit](https://github.com/dkupratis-debug/support-qa-toolkit) — Turns sample support tickets into structured bug reports and explains which severity rule matched.
- [api-test-suite](https://github.com/dkupratis-debug/api-test-suite) — JSONPlaceholder client and pytest contract tests. Mocked by default.
- [FlaskAppEnhanced](https://github.com/dkupratis-debug/FlaskAppEnhanced) — Flask app with CSRF, rate limits, and security headers.
- [log-watcher](https://github.com/dkupratis-debug/log-watcher) — Log-watching CLI (1.0.0). Parses common log formats, flags error-rate spikes and repeated error types, text or JSON output, and follow mode for a growing file.
- [November portfolio build log](https://dave-github-portfolio.deed.page/)
- [Log Spike Action](https://github.com/dkupratis-debug/log-spike-action), a work in progress for flagging error spikes in CI logs.

</details>

## Experience

I bring about 22 years in IT and an MBA, with experience in enterprise support, cloud operations, and ERP automation. I’m based in Durango, Colorado, and open to software engineering, support engineering, and QA automation roles, including contract work.

- **Customer support (current):** Customer support at SoundTraxx; handle 100+ customer emails and tickets a week (DCC decoder setup, CV programming, install troubleshooting, repairs and returns), and built reply templates, KB docs, a QA test setup, and support automation scripts.
- **Support engineering:** Senior Support Consultant / Support Engineer at SAP (Active Global Support); resolved 50–100 cases a month across SAP ERP (ECC), BusinessObjects, and Basis, with escalations and root-cause work alongside dev teams.
- **Systems & cloud:** Cloud System Engineer at Medidata; AWS, Windows Server, and VMware with monitoring, on-call incident response, migrations, and automation scripts.
- **ERP & automation:** NetSuite Lead at Open Society Foundations for 200+ users; SuiteScript, integrations, workflows and approvals, and reporting.
- **Consulting & teaching:** Founder of CR8Haven LLC, IT consulting since 2017 (support, Microsoft 365 and Google Workspace, security hardening); taught ethical hacking and cybersecurity at Cybrary.

## Tech stack

<p>
  <strong>Build</strong><br />
  <img src="https://img.shields.io/badge/Python-28628F?style=for-the-badge&amp;logo=python&amp;logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/TypeScript-235A97?style=for-the-badge&amp;logo=typescript&amp;logoColor=white" alt="TypeScript" />
  <img src="https://img.shields.io/badge/React-1F536C?style=for-the-badge&amp;logo=react&amp;logoColor=white" alt="React" />
  <img src="https://img.shields.io/badge/FastAPI-006A5E?style=for-the-badge&amp;logo=fastapi&amp;logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Flask-313857?style=for-the-badge&amp;logo=flask&amp;logoColor=white" alt="Flask" />
  <img src="https://img.shields.io/badge/PostgreSQL-2C567B?style=for-the-badge&amp;logo=postgresql&amp;logoColor=white" alt="PostgreSQL" />
</p>

<p>
  <strong>Test</strong><br />
  <img src="https://img.shields.io/badge/pytest-3B5E79?style=for-the-badge&amp;logo=pytest&amp;logoColor=white" alt="pytest" />
  <img src="https://img.shields.io/badge/Playwright-38705B?style=for-the-badge&amp;logo=playwright&amp;logoColor=white" alt="Playwright" />
</p>

<p>
  <strong>Deliver</strong><br />
  <img src="https://img.shields.io/badge/Docker-145B96?style=for-the-badge&amp;logo=docker&amp;logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/GitHub%20Actions-43539B?style=for-the-badge&amp;logo=githubactions&amp;logoColor=white" alt="GitHub Actions" />
  <img src="https://img.shields.io/badge/Linux-6D5525?style=for-the-badge&amp;logo=linux&amp;logoColor=white" alt="Linux" />
</p>

<details>
<summary>GitHub activity</summary>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/dkupratis-debug/dkupratis-debug/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/dkupratis-debug/dkupratis-debug/output/github-contribution-grid-snake.svg" />
    <img alt="GitHub contribution grid snake animation" src="https://raw.githubusercontent.com/dkupratis-debug/dkupratis-debug/output/github-contribution-grid-snake.svg" />
  </picture>
</p>

</details>
