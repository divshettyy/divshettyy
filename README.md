# Divith Shetty

I’m an application security engineer. I review web and mobile apps, APIs and source code, with a focus on authorization and business logic. I build tools for the parts of an assessment that need careful judgment, including deciding which findings to report and whether a package is affected.

My certifications include CEH, CRTP and CAISP. [Contact me on LinkedIn](https://www.linkedin.com/in/divith-shetty)

## Selected work

### Preserve the evidence when two reviewers report the same issue

Two reviewers find the same missing security header. An assessor needs one finding for remediation and both observations for the audit trail. In **pentest-toolkit**, an offline example feeds two synthetic records into the reporting CLI. The Markdown output contains one low-severity finding and names both sources. A clean Ubuntu job installs the checked-out package with pipx and Python 3.12, then runs the README example outside the repository. It checks both evidence notes in the generated report.

[Try the reporting example](https://github.com/divshettyy/pentest-toolkit/blob/2a0b047cbd386ddcee82732308a8705f51b0456b/README.md#try-the-installed-reporter-offline) · [See the installed report and checks](https://github.com/divshettyy/pentest-toolkit/actions/runs/48592192594/job/149316379545)

### Measure when a package version raises a false alarm

An upstream version alone can be misleading when a Linux distributor backports a security fix. I tested **CVE Hunter** against a frozen set of three curl and Requests advisories. A simple version cutoff got 9 of 13 labeled cases right. Inventory triage initially got 11 right. After adding Ubuntu’s published fixed package revisions, it got all 13 right and returned “unknown” for the three missing versions. On two additional advisories, the same rules got 9 of 11 labeled versions right, with two false alarms on patched Ubuntu packages and two correct abstentions for missing versions.

Run `python -m benchmarks.advisory_inventory` from the project root to see each prediction beside its label. The cases were hand-selected to exercise affected ranges and package revisions.

[Read the labeled cases](https://github.com/divshettyy/cve-hunter/blob/03397c0cc92a291917504d3dd096e8d3b96fe904/benchmarks/advisory_cases.json) · [Compare the regression and new advisory results](https://github.com/divshettyy/cve-hunter/actions/runs/48811217473)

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
