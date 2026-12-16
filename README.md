<p align="center">
  <picture>
    <source media="(max-width: 620px)" srcset="assets/sunset-run-mobile.svg" />
    <img src="assets/sunset-run.svg" width="1000" alt="David Kupratis, software engineering and QA automation in Durango, Colorado." />
  </picture>
</p>

### Software engineer · Python, TypeScript, APIs and QA automation

<p align="center">
  <img src="assets/profile-typing.svg" width="475" alt="Python, TypeScript, APIs and QA automation" />
</p>

I’m **Dave Kupratis**, a software engineer in Durango, Colorado. I build Python APIs and TypeScript tools for support and QA automation, and I bring about 22 years in IT across enterprise support, cloud operations and ERP systems. I’m **open to software engineering roles**, plus support engineering, QA automation and contract work.

<p align="center">
  <a href="https://dkupratis-debug.github.io/"><strong>Portfolio: dkupratis-debug.github.io</strong></a> ·
  <a href="https://www.linkedin.com/in/davidkupratis"><strong>LinkedIn</strong></a> ·
  <a href="./assets/david-kupratis-project-brief.pdf?raw=true">Project brief (PDF)</a> ·
  <a href="https://dkupratis-debug.github.io/journal/">Blog</a>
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

**Languages**

<p>
  <a href="https://github.com/dkupratis-debug/ticket-triage-service/blob/main/src/ticket_triage/main.py#L12-L36"><img src="assets/stack/python.svg" height="44" alt="Python" title="Python · Ticket Triage API" /></a>
  <a href="https://github.com/dkupratis-debug/ticket-triage-service/blob/main/web/src/api.ts#L1-L20"><img src="assets/stack/typescript.svg" height="44" alt="TypeScript" title="TypeScript · Typed API client" /></a>
  <a href="https://github.com/dkupratis-debug/invoice-reconciliation/blob/main/reconcile.mjs#L66"><img src="assets/stack/javascript.svg" height="44" alt="JavaScript" title="JavaScript · Invoice matching" /></a>
  <a href="https://github.com/dkupratis-debug/FlaskAppEnhanced/blob/main/tools/dashboard/collector.py#L222-L284"><img src="assets/stack/sql.svg" height="44" alt="SQL" title="SQL · Dashboard queries" /></a>
</p>

## Featured projects

| Project | What it does | Stack | Try it |
| --- | --- | --- | --- |
| [**Ticket Triage Service**](https://github.com/dkupratis-debug/ticket-triage-service) | Support ticket API and web app. Rules suggest a category and priority, agents can correct them, and a regression test checks that corrections survive a rerun. | FastAPI · PostgreSQL · React · TypeScript · Docker | [Walkthrough](https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1) |
| [**Invoice Reconciliation**](https://github.com/dkupratis-debug/invoice-reconciliation) | Compares two invoice CSV exports in the browser and flags missing invoices, duplicates, and amount or currency mismatches. Runs fully client-side. | JavaScript · CSV | [Live demo](https://dkupratis-debug.github.io/invoice-reconciliation/) |
| [**Status Monitor**](https://github.com/dkupratis-debug/status-monitor) | Uptime monitor and public status page. Shows 24-hour and 7-day uptime, last check time and overdue checks, and separates missing checks from failures. | FastAPI · PostgreSQL · React · TypeScript | [Live dashboard](https://dkupratis-debug.github.io/status-monitor/) |
| [**Playwright QA Demo**](https://github.com/dkupratis-debug/playwright-qa-demo) | End-to-end browser tests for sign-in, inventory, cart and checkout on a practice store. [Recorded Chromium CI run: 12 passed](https://github.com/dkupratis-debug/playwright-qa-demo/actions/runs/46774249004). | Playwright · pytest · GitHub Actions | [Code](https://github.com/dkupratis-debug/playwright-qa-demo) |
| [**CI Regression Report**](https://github.com/dkupratis-debug/ci-regression-report) | Compares CI test reports by test ID to catch new failures, skipped checks and lost coverage. In the recorded example it found 3 missing checkout tests. | Python · JSON | [Walkthrough](https://dkupratis-debug.github.io/labs/ci-coverage/) |
| [**FlaskAppEnhanced**](https://github.com/dkupratis-debug/FlaskAppEnhanced) | Flask app scaffold with CSRF protection, rate limits, security headers, tests and CI. | Flask · pytest · Ruff | [Code](https://github.com/dkupratis-debug/FlaskAppEnhanced) |

**Project replays**

<p align="center">
  <a href="https://dkupratis-debug.github.io/ticket-triage-service/?walkthrough=1">
    <img src="assets/ticket-triage-featured-replay.gif" width="820" alt="Fictional missing-invoices ticket. The rules suggest Billing and Urgent. The agent sets How-to and Low, and both corrections survive the rerun." />
  </a>
</p>

<p align="center">
  <a href="https://dkupratis-debug.github.io/invoice-reconciliation/">
    <img src="assets/invoice-reconciliation-replay.gif" width="500" alt="Fictional invoice comparison. Selecting Include matches displays all seven invoice IDs, with two matches and five to review." />
  </a>
</p>

<p align="center">
  <a href="https://dkupratis-debug.github.io/status-monitor/#example">
    <img src="assets/status-window.svg" width="900" alt="One successful check gives 100% observed uptime, with only 0.35% coverage. The other 287 periods are unknown." />
  </a>
</p>

<p align="center">
  <a href="https://dkupratis-debug.github.io/status-monitor/">
    <img src="assets/status-monitor-replay.gif" width="660" alt="Status Monitor dashboard with 24-hour and 7-day uptime, recent check history, and the last recorded check." />
  </a>
</p>

**Also:** [Support QA Toolkit](https://github.com/dkupratis-debug/support-qa-toolkit) (turns sample tickets into structured bug reports) · [API Test Suite](https://github.com/dkupratis-debug/api-test-suite) (pytest API contract tests) · [Log Watcher](https://github.com/dkupratis-debug/log-watcher) (flags error spikes in growing logs) · [Log Spike Action](https://github.com/dkupratis-debug/log-spike-action) (released GitHub Action for error spikes in CI logs, usable as dkupratis-debug/log-spike-action@v1)

<details>
<summary>Defensive security tools (offline Python, fictional data)</summary>

- [Restore Drill](https://github.com/dkupratis-debug/restore-drill) checks a restored folder against a SHA-256 manifest.
- [Access Review Diff](https://github.com/dkupratis-debug/access-review-diff) compares approved and current grants and lists unexpected privileged access first.
- [MFA Coverage Review](https://github.com/dkupratis-debug/mfa-coverage-review) compares MFA enrollment with enforcement.
- [Certificate Renewal Planner](https://github.com/dkupratis-debug/certificate-renewal-planner) sorts a local inventory by expiry and flags renewals without owners.

</details>

**Railroad scenes**

<p align="center">
  <img src="assets/durango-motion.webp" width="900" alt="An amber locomotive passes a Durango station." />
</p>

<p align="center">
  <img src="assets/colorado-rail-arrival.webp" width="720" alt="Illustration of a model switcher locomotive on a Colorado mountain railroad at blue hour" />
</p>

<p align="center">
  <img src="assets/switcher.svg" width="680" alt="Animated side view of a center-cab model locomotive, with its trucks and headlight labeled" />
</p>

<p align="center">
  <img src="assets/dispatch-profile-motion.webp" width="680" alt="Illustrated railroad dispatch studio. Two locomotives arrive in the mountains as a simulated terminal reads Ticket In, Tests Pass, and Route Clear." />
</p>

<p align="center">
  <img src="assets/durango-defense-motion.webp" width="700" alt="In a fictional defensive-security demo, an amber 44-tonner and a teal switcher cross a Colorado rail scene. The terminal types Hash Match, Grants OK, and Spike Flagged." />
</p>

<p align="center">
  <img src="assets/durango-express.svg" width="960" alt="Explore the Dispatch Board labs. An illustrated steam train crosses a Colorado trestle at twilight." />
</p>

## Tech stack

<p>
  <img src="assets/stack/python.svg" height="40" alt="Python" title="Python" />
  <img src="assets/stack/typescript.svg" height="40" alt="TypeScript" title="TypeScript" />
  <img src="assets/stack/javascript.svg" height="40" alt="JavaScript" title="JavaScript" />
  <img src="assets/stack/sql.svg" height="40" alt="SQL" title="SQL" />
  <img src="assets/stack/fastapi.svg" height="40" alt="FastAPI" title="FastAPI" />
  <img src="assets/stack/flask.svg" height="40" alt="Flask" title="Flask" />
  <img src="assets/stack/react.svg" height="40" alt="React" title="React" />
  <img src="assets/stack/postgresql.svg" height="40" alt="PostgreSQL" title="PostgreSQL" />
  <img src="assets/stack/sqlalchemy.svg" height="40" alt="SQLAlchemy" title="SQLAlchemy" />
  <img src="assets/stack/pytest.svg" height="40" alt="pytest" title="pytest" />
  <img src="assets/stack/playwright.svg" height="40" alt="Playwright" title="Playwright" />
  <img src="assets/stack/githubactions.svg" height="40" alt="GitHub Actions" title="GitHub Actions" />
  <img src="assets/stack/docker.svg" height="40" alt="Docker" title="Docker" />
  <img src="assets/stack/linux.svg" height="40" alt="Linux" title="Linux" />
</p>

**Support and IT background:** SAP ERP · NetSuite / ERP · AWS · Microsoft 365 · Google Workspace · security hardening

## Experience

- **Customer Support, SoundTraxx** (current). Troubleshoot DCC decoder installs and CV programming, and build reply templates, knowledge base guides, a QA test setup and automation scripts.
- **Founder & Senior IT Consultant, CR8Haven LLC** (2017 to present). IT support, Microsoft 365 and Google Workspace consulting, and security hardening.
- **NetSuite Lead, Open Society Foundations.** Administered NetSuite and built SuiteScript customizations, integrations, workflows and reporting.
- **Cloud System Engineer, Medidata.** Monitoring, on-call incident response and migrations across AWS, Windows Server and VMware.
- **Senior Support Consultant, SAP Active Global Support.** Handled escalations and root-cause analysis across SAP ERP (ECC), BusinessObjects and Basis.
- **Instructor, Cybrary.** Taught ethical hacking and cybersecurity.

## Writing

- [How to Detect Missing Playwright Tests in CI](https://dkupratis-debug.github.io/journal/missing-tests/)
- [How to Measure Uptime When Checks Go Missing](https://dkupratis-debug.github.io/journal/uptime-gaps/)
- [How to Read Rotating Log Files on Windows with Python](https://dkupratis-debug.github.io/journal/windows-log-rotation/)

## Contact

Portfolio: [dkupratis-debug.github.io](https://dkupratis-debug.github.io/) · LinkedIn: [davidkupratis](https://www.linkedin.com/in/davidkupratis) · [Project notes](https://dkupratis-debug.github.io/dave/) · [RSS feed](https://dkupratis-debug.github.io/dave/feed.xml)

Select **Follow** on my profile for project updates.

<p align="center">
  <img src="assets/fox-workbench-motion.webp" width="680" alt="A fox at a workbench computer. The screen reads Support Lab and Hash Match, with a model train on the shelf." />
</p>
