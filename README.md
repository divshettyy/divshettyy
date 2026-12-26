# Divith D Shetty

I’m an **Offensive Security Consultant (Web/API/Mobile/AI Security)** with
4+ years in BFSI security. Most recently I was an Associate at
Alvarez & Marsal; I’m currently on a career break and available
immediately. Based in Udupi, India — open to relocation (visa
sponsorship required outside India).

I review web and mobile apps, APIs and source code, with a focus on
authorization and business logic. I build tools for the parts of an
assessment that need careful judgment, including deciding which
findings to report and whether a package is affected.

Certifications: CEH v12, MCRTA/CRTP, CAISP. HTB COAE/CPTS in progress.
Languages: English, Hindi, Kannada, Tulu.

[Contact me on LinkedIn](https://www.linkedin.com/in/divith-shetty) · [divithdshetty@gmail.com](mailto:divithdshetty@gmail.com) · [Resume](RESUME.md)

## Selected work

### Preserve the evidence when two reviewers report the same issue

Two reviewers find the same missing security header. An assessor needs one finding for remediation and both observations for the audit trail. In **pentest-toolkit**, an offline example feeds two synthetic records into the reporting CLI. The Markdown output contains one low-severity finding and names both sources. A clean Ubuntu job installs the checked-out package with pipx and Python 3.12, then runs the README example outside the repository. It checks both evidence notes in the generated report.

[Try the reporting example](https://github.com/divshettyy/pentest-toolkit/blob/2a0b047cbd386ddcee82732308a8705f51b0456b/README.md#try-the-installed-reporter-offline) · [See the installed report and checks](https://github.com/divshettyy/pentest-toolkit/actions/runs/48592192594/job/149316379545)

### Measure when a package version raises a false alarm

When a Linux distributor backports a fix, an older version number can raise a false alarm. I tested **CVE Hunter** against 13 hand-labeled package versions. A simple cutoff got 9 right. The inventory checker got 11 right on its first run and 13 after I added Ubuntu’s package records.

I then tried two more advisories. The checker got 9 of 11 right. Both errors involved curl packages patched by Ubuntu. After adding the published revisions, it got all 11 right on the same cases and returned “unknown” for both missing versions. That second run checks the fix on known examples.

Run `python -m benchmarks.advisory_inventory --suite holdout` from the project root to see the second set of predictions and labels.

[Read the labeled cases](https://github.com/divshettyy/cve-hunter/blob/03397c0cc92a291917504d3dd096e8d3b96fe904/benchmarks/advisory_cases.json) · [First evaluation](https://github.com/divshettyy/cve-hunter/actions/runs/48811217473) · [Retest after the fix](https://github.com/divshettyy/cve-hunter/actions/runs/48920567350)

## More projects

### Security

| Repo | What it does |
|------|-------------|
| [**pentest-toolkit**](https://github.com/divshettyy/pentest-toolkit) | Offline reporting and assessment toolkit — see the evidence example above. |
| [**cve-hunter**](https://github.com/divshettyy/cve-hunter) | Package/advisory inventory checker measured against hand-labeled cases — see above. |
| [**Red-Team**](https://github.com/divshettyy/Red-Team) | Red-team research workspace: engagement tracking, findings, reporting and a 127-entry ATT&CK technique library. Orchestration execution phases are prototypes, not autonomous — the README states the honest status. |
| [**Dorks**](https://github.com/divshettyy/Dorks) | Searchable reference for Google and Shodan queries. |

### Other tools

| Repo | What it does |
|------|-------------|
| [**aura**](https://github.com/divshettyy/aura) | Local voice assistant for Windows — offline wake word + STT, permission-gated actions, Claude as the AI brain. |
| [**pricepilot**](https://github.com/divshettyy/pricepilot) | Compares shopping offers and price history. Shows what is due at checkout and what comes back later. [Try the offline demo](https://github.com/divshettyy/pricepilot#try-a-comparison). |
| [**clipforge**](https://github.com/divshettyy/clipforge) | Turns long videos into captioned vertical clips using transcription and face tracking. |
| [**in-vinci**](https://github.com/divshettyy/in-vinci) | Beat-synced phonk motorcycle reel maker — committed Python engine (beat detection, clip analysis, cut plans) + local ffmpeg render to vertical 9:16. Media does not ship with the repo. |
| [**gig-radar**](https://github.com/divshettyy/gig-radar) | Freelance radar — polls 9 feeds, dedupes, filters remote AI work, alerts via email/SMS with local dashboard. |

[Browse all public repositories](https://github.com/divshettyy?tab=repositories)
