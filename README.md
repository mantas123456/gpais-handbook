# GPAIS Packaging Handbook

Free, practical guide to packaging accounting and reporting in Lithuania's GPAIS
system: who reports, the product-unit list, the journal, deadlines, and how to turn
a company's own files into records GPAIS accepts, with an audit trail.

**Read it:** https://mantas123456.github.io/gpais-handbook/

- Every regulatory fact is in [`data/regulations.yml`](data/regulations.yml) with its
  source and the date it was last checked. CI fails when a fact is 180 days old.
- Every worked-example number is recomputed by a test in [`tests/`](tests/).
- English and Lithuanian (*lietuvių kalba*), switchable on every page.

Not legal advice. Text CC BY 4.0, code MIT.

## Build locally

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
python scripts/check_facts.py && pytest -q && mkdocs build --strict
mkdocs serve
```
