# CLAUDE.md: GPAIS Packaging Handbook

MkDocs Material handbook on Lithuania's GPAIS packaging accounting, published on
GitHub Pages. Sister projects with the same conventions:
`mantas123456/esg-workflows-handbook`, `mantas123456/lab-accreditation-handbook`.

## Single sources of truth

- `data/regulations.yml`: every regulatory fact, with an https source and
  `last_checked`. A page states only facts that are in this file and lists their ids
  in its front matter `facts: [...]`. `status: to-verify` marks a fact read in a
  draft or secondary source; the page must say so.
- `mkdocs.yml` nav: every page is listed there.

## Checks before every commit

```bash
python scripts/build_templates.py  # Excel templates into docs/downloads (not committed)
python scripts/check_facts.py   # 0 errors
pytest -q                       # worked examples; templates recalculated if LibreOffice is installed
mkdocs build --strict
```

## Writing rules

- Plain English, short sentences; readers work in a second language.
- GPAIS terms stay Lithuanian next to an English gloss. XML element names are quoted
  exactly as GPAIS's schemas spell them (`kiekisPakuoteje`, `gavimoBudas`). Never
  invent a Lithuanian label: if it is not in a source, use the English gloss only.
- Explain rules in your own words; cite the law (e-seimas) and GPAIS guides. Never
  copy guide text.
- Worked examples use made-up companies (UAB Pavyzdys) and every number is
  recomputed by a test.
- No real client names, files or figures, ever.
- Not legal advice: show the test and the source, never tell a reader they are in
  or out of scope.
- `kiekisPakuoteje` is how many sales items ONE package holds; tonnes per line =
  pieces x weight of one package / items per package.

## Languages

English (`page.md`) and Lithuanian (`page.lt.md`), paired by file name through
mkdocs-static-i18n (suffix structure). Every change to an English page is made to
its Lithuanian twin in the same commit; nav labels are translated in `mkdocs.yml`
(`nav_translations`). The calculator reads the page language
(`javascripts/tonnes.js`). Lithuanian uses a decimal comma in prose and tables.
