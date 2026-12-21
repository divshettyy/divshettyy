# Divith Shetty

I’m an application security engineer. I review web and mobile apps, APIs and source code, with a focus on authorization and business logic. I build tools for the parts of an assessment that need careful judgment, including deciding which findings to report and whether a package is affected.

My certifications include CEH, CRTP and CAISP. [Contact me on LinkedIn](https://www.linkedin.com/in/divith-shetty)

## Selected work

### Preserve the evidence when two reviewers report the same issue

Two reviewers find the same missing security header. An assessor needs one finding for remediation and both observations for the audit trail. In **pentest-toolkit**, an offline example feeds two synthetic records into the reporting CLI. The Markdown output contains one low-severity finding and names both sources. A clean Ubuntu job installs the checked-out package with pipx and Python 3.12, then runs the README example outside the repository. It checks both evidence notes in the generated report.

[Try the reporting example](https://github.com/divshettyy/pentest-toolkit/blob/2a0b047cbd386ddcee82732308a8705f51b0456b/README.md#try-the-installed-reporter-offline) · [See the installed report and checks](https://github.com/divshettyy/pentest-toolkit/actions/runs/48592192594/job/149316379545)

### Measure when a package version raises a false alarm

When a Linux distributor backports a fix, an older version number can raise a false alarm. I tested **CVE Hunter** against 13 hand-labeled package versions. A simple cutoff got 9 right. The inventory checker got 11 right on its first run and 13 after I added Ubuntu’s package records.

I then tried two more advisories. The checker got 9 of 11 right. Both errors involved curl packages patched by Ubuntu. After adding the published revisions, it got all 11 right on the same cases and returned “unknown” for both missing versions. That second run checks the fix on known examples.

Run `python -m benchmarks.advisory_inventory --suite holdout` from the project root to see the second set of predictions and labels.

[Read the labeled cases](https://github.com/divshettyy/cve-hunter/blob/03397c0cc92a291917504d3dd096e8d3b96fe904/benchmarks/advisory_cases.json) · [First evaluation](https://github.com/divshettyy/cve-hunter/actions/runs/48811217473) · [Retest after the fix](https://github.com/divshettyy/cve-hunter/actions/runs/48920567350)

## Reproducible examples

These examples use synthetic data. Each link points to the revision that was tested.

- [**Citation Check**](https://github.com/divshettyy/cve-hunter/blob/80febe62029e5387d68a988d03f5348c3a335e61/citation_review/README.md) — Compare 168 sample citations with a reference list. Review 96 exceptions offline, save notes and export the rows that need follow-up. [View checks](https://github.com/divshettyy/cve-hunter/actions/runs/49189198319)
- [**PricePilot**](https://github.com/divshettyy/pricepilot/blob/853c8274d3acf885bb9bd14708f6109e86fd82e4/tests/check_marketplace_pages.py) — Replay two simulated shopping pages in Chromium. Check that a changed discount is picked up and two product variants stay separate. [View checks](https://github.com/divshettyy/pricepilot/actions/runs/49189003417)
- [**In-Vinci**](https://github.com/divshettyy/in-vinci/blob/549af18f9901044e15c581e640cf55792d7dc1a5/tests/test_long_export.py) — Render 120 synthetic clips at mixed source frame rates, then decode all 3,000 output frames and compare every cut with the plan. [View checks](https://github.com/divshettyy/in-vinci/actions/runs/49189653223)

## More projects

### Security

| Repo | What it does |
|------|-------------|
| [**Red-Team**](https://github.com/divshettyy/Red-Team) | Workspace for organizing security assessments and tracking coverage. |
| [**Dorks**](https://github.com/divshettyy/Dorks) | Searchable reference for Google and Shodan queries. |

### Other tools

| Repo | What it does |
|------|-------------|
| [**aura**](https://github.com/divshettyy/aura) | Local voice assistant for Windows — offline wake word + STT, permission-gated actions, Claude as the AI brain. |
| [**pricepilot**](https://github.com/divshettyy/pricepilot) | Compares shopping offers and price history. Shows what is due at checkout and what comes back later. [Try the offline demo](https://github.com/divshettyy/pricepilot#try-a-comparison). |
| [**clipforge**](https://github.com/divshettyy/clipforge) | Turns long videos into captioned vertical clips using transcription and face tracking. |
| [**in-vinci**](https://github.com/divshettyy/in-vinci) | Beat-synced phonk motorcycle reel maker — librosa beat detection → aligned vertical 9:16 edit. |
| [**gig-radar**](https://github.com/divshettyy/gig-radar) | Freelance radar — polls 9 feeds, dedupes, filters remote AI work, alerts via email/SMS with local dashboard. |

[Browse all public repositories](https://github.com/divshettyy?tab=repositories)
