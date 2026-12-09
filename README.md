<h1 align="center">
  <img src="assets/profile-banner.webp" alt="David Kupratis — Software engineer · Support, QA and automation" width="854" />
</h1>

<p align="center">
  <img src="assets/profile-typing.svg" alt="Python, TypeScript, APIs, and QA automation" width="520" />
</p>

<p align="center">
  I build Python and TypeScript applications for support teams, with a focus on APIs, testing, and automation. I bring about 22 years in IT and an MBA, with experience in enterprise support, cloud operations, and ERP automation.
</p>

<p align="center">
  Based in Durango, Colorado. Open to software engineering, support engineering, and QA automation roles, including contract work.
</p>

<p align="center">
  <strong><a href="https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1">Try the Ticket Triage walkthrough</a></strong> · <strong><a href="https://dkupratis-debug.github.io/invoice-reconciliation/">Try Invoice Reconciliation</a></strong> · <strong><a href="./assets/david-kupratis-project-brief.pdf?raw=true">Download project brief (PDF)</a></strong>
</p>

<p align="center">
  <a href="https://dkupratis-debug.github.io/">Portfolio and case studies</a> · <a href="https://www.linkedin.com/in/davidkupratis">LinkedIn</a>
</p>

<h2 align="center">Featured projects</h2>

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Ticket Triage Service</h3>
      <a href="https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1"><img src="https://raw.githubusercontent.com/dkupratis-debug/ticket-triage-service/119c6abe7bf84782a9184d9ecb0d6a8a436bd52c/docs/screenshots/ticket-list.png" alt="Open the Ticket Triage walkthrough. The screenshot shows the ticket list with status, category, and priority filters." width="400" /></a>
      <h4>From a support case to a regression test</h4>
      <ol>
        <li><strong>Report.</strong> A fictional missing-invoice ticket gets Billing and Urgent. <a href="https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1">Open the sample ticket</a> without signing in.</li>
        <li><strong>Decision.</strong> An agent can correct both the category and the priority. <a href="https://dkupratis-debug.github.io/#case-ticket-triage">Read the case study</a>.</li>
        <li><strong>Test.</strong> Save How-to and Low, rerun triage, and verify both corrections persist. <a href="https://github.com/dkupratis-debug/ticket-triage-service/blob/119c6abe7bf84782a9184d9ecb0d6a8a436bd52c/tests/test_tickets.py#L177-L201">Read the regression test</a>.</li>
      </ol>
      <p><a href="https://dkupratis-debug.github.io/ticket-triage-service/">Sign in to the live demo</a> · <a href="https://github.com/dkupratis-debug/ticket-triage-service#try-it-live">Demo credentials</a> · <a href="https://github.com/dkupratis-debug/ticket-triage-service">Code</a></p>
      <details>
        <summary>Watch the Ticket Triage replay (8 seconds)</summary>
        <p><img src="assets/ticket-override-replay.gif" alt="Fictional ticket replay. Rules suggest Billing and Urgent. The agent saves How-to and Low. Re-triage keeps both corrections." width="400" /></p>
      </details>
    </td>
    <td width="50%" valign="top">
      <h3>Status Monitor</h3>
      <a href="https://dkupratis-debug.github.io/status-monitor/"><img src="assets/status-monitor.png" alt="Open the Status Monitor demo, shown with service uptime and recent checks" width="400" /></a>
      <p>Compare 24-hour and 7-day uptime on a service card and see when the latest result from a scheduled HTTP check was recorded.</p>
      <p><a href="https://dkupratis-debug.github.io/status-monitor/">Live status page</a> · <a href="https://dkupratis-debug.github.io/#case-status-monitor">Case study</a> · <a href="https://github.com/dkupratis-debug/status-monitor">Code</a></p>
      <p><a href="https://github.com/dkupratis-debug/status-monitor/blob/76792c7d44b6caa6bab58c38ac5a668b53cf9e81/web/src/App.test.tsx#L107-L197">Frontend tests for check times, empty history, and request failures</a></p>
      <details>
        <summary>Watch the Status Monitor replay (8 seconds)</summary>
        <p><img src="assets/status-monitor-replay.gif" alt="Fictional status page replay. Read the current health, compare 24-hour and 7-day uptime, and find the Last checked timestamp." width="400" /></p>
      </details>
    </td>
  </tr>
</table>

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

## More projects

| Project | What it does |
| --- | --- |
| [Invoice Reconciliation](https://github.com/dkupratis-debug/invoice-reconciliation) | Compare ledger and source invoice exports. Flags missing IDs, duplicates, and differences in currency or amount. [Try the sample data](https://dkupratis-debug.github.io/invoice-reconciliation/). |
| [CI Regression Report](https://github.com/dkupratis-debug/ci-regression-report) | All tests passed in two recorded local Playwright runs (12/12 and 9/9). The report flagged three missing checkout checks. [Reproduce the result](https://github.com/dkupratis-debug/ci-regression-report/blob/bef981d3384a412dc64123065d3b153e62292c5d/examples/playwright/README.md). |
| [Playwright QA Demo](https://github.com/dkupratis-debug/playwright-qa-demo) | Browser tests for sign-in, inventory, cart, and checkout. [All 12 passed in Chromium CI](https://github.com/dkupratis-debug/playwright-qa-demo/actions/runs/46774249004). |
| [Support QA Toolkit](https://github.com/dkupratis-debug/support-qa-toolkit) | Turns sample support tickets into structured bug reports and explains which severity rule matched. |
| [api-test-suite](https://github.com/dkupratis-debug/api-test-suite) | JSONPlaceholder client and pytest contract tests. Mocked by default. |
| [FlaskAppEnhanced](https://github.com/dkupratis-debug/FlaskAppEnhanced) | Flask app with CSRF, rate limits, and security headers. |
| [log-watcher](https://github.com/dkupratis-debug/log-watcher) | Log-watching CLI (1.0.0). Parses common log formats, flags error-rate spikes and repeated error types, text or JSON output, and follow mode for a growing file. |

## Experience

- **Customer support (current):** Customer support at SoundTraxx; handle 100+ customer emails and tickets a week (DCC decoder setup, CV programming, install troubleshooting, repairs and returns), and built reply templates, KB docs, a QA test setup, and support automation scripts.
- **Support engineering:** Senior Support Consultant / Support Engineer at SAP (Active Global Support); resolved 50–100 cases a month across SAP ERP (ECC), BusinessObjects, and Basis, with escalations and root-cause work alongside dev teams.
- **Systems & cloud:** Cloud System Engineer at Medidata; AWS, Windows Server, and VMware with monitoring, on-call incident response, migrations, and automation scripts.
- **ERP & automation:** NetSuite Lead at Open Society Foundations for 200+ users; SuiteScript, integrations, workflows and approvals, and reporting.
- **Consulting & teaching:** Founder of CR8Haven LLC, IT consulting since 2017 (support, Microsoft 365 and Google Workspace, security hardening); taught ethical hacking and cybersecurity at Cybrary.

**Tools:** Python, TypeScript, FastAPI, Flask, PostgreSQL, Docker, GitHub Actions, React, and Linux.

## Earlier work

- [November portfolio build log](https://dave-github-portfolio.deed.page/)
- [Log Spike Action](https://github.com/dkupratis-debug/log-spike-action), a work in progress for flagging error spikes in CI logs.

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
