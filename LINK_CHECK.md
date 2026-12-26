# Link check — apply note (blocked on workflow permission)

`tools/check_links.py` + tests are in this PR (3/3 local, README+RESUME
0 problems offline). Pushing `.github/workflows/link-check.yml` returned
403 "Resource not accessible by integration" (GitHub App lacks workflows
permission), so Vin adds this file via GitHub UI / local clone:

```yaml
name: Link check
on:
  push:
  pull_request:
  workflow_dispatch:
  schedule:
    - cron: "0 6 * * 1"  # weekly external-link check
permissions:
  contents: read
jobs:
  links:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Unit tests
        run: python -m unittest discover -s tests -v
      - name: Relative links (offline, gating)
        run: python tools/check_links.py
      - name: External links (weekly/manual only, gating when run)
        if: github.event_name == 'schedule' || github.event_name == 'workflow_dispatch'
        run: python tools/check_links.py --external
```
Until then run locally: `python tools/check_links.py` (add `--external`
for HEAD checks).
