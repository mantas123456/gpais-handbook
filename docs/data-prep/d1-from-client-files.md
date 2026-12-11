---
step: D1
status: draft
last_checked: 2026-12-11
facts: [journal-quarterly, product-list-fields]
---

# D1 From client files to a GPAIS journal

## In one sentence

Turn whatever a client sends (sales exports, purchase lists, sometimes PDFs)
into journal records through fixed stages, each of which keeps every row it
was given.

## Who does this

Someone preparing GPAIS records for several companies: an in-house team, an
accountant or a compliance service provider.

## The stages

Every company's files look different. GPAIS's journal does not. So split the
work in two: a part that is different per company, and a part that is the
same for all.

```mermaid
flowchart LR
  subgraph per[Per company: configured, not coded]
    A[Receive] --> B[Map columns] --> C[Clean] --> D[Normalise] --> E[Transform]
  end
  subgraph same[Same for every company]
    F[Aggregate] --> G[Match packaging] --> H[Validate] --> I[Generate] --> J[Report]
  end
  E --> F
```

| Stage | What it does | What it must not do |
|---|---|---|
| Receive | Store each file as received, under its hash | Change the file |
| Map | Find the columns: code, date, quantity, operation | Interpret values |
| Clean | Read numbers and dates (a comma is the Lithuanian decimal sign); drop layout rows **with a reason** | Drop a row silently |
| Normalise | Client codes to GPAIS product codes; units to pieces | Guess a code |
| Transform | Client movements to GPAIS operations and receipt methods | Hide a rule in code for one client |
| Aggregate | Sum to one record per product, date, receipt method and operation | Lose a piece |
| Match | Attach each product's packaging lines from the product-unit list | Skip an unknown product |
| Validate | Run the checks in [D3](d3-checks-before-filing.md) | Pass on a warning nobody read |
| Generate | Write the journal (and new product units) for upload | Reuse a record id |
| Report | A human-readable journal and weights for sign-off | |

## Rules that keep it defensible

1. **Every row in, every row out.** A stage's rows leave it, or go to a
   reject list with a reason. The counts reconcile at every boundary.
2. **Per-company behaviour is configuration.** Column names, sheets, date
   formats, which movement is an export: all in a config file per company,
   not in the code.
3. **Nothing past aggregation knows which company it is.** If a rule seems to
   need it, the configuration is missing something.
4. **Decimal arithmetic.** Tonnes to six decimals add up wrongly in binary
   floating point. Use decimal types end to end.

## Common mistakes

- **Copy-pasting last quarter's spreadsheet.** The formulas follow the rows;
  the new rows do not follow the formulas.
- **Filtering blank rows in Excel.** Some "blank" rows carry the quantity in
  a merged cell.

## Sources

- GPAIS,
  [producers' and importers' guide (EN)](https://gpais.eu/documents/20143/2609924905/GII+producers+and+importers-EN_2025+02_final.pdf/9e1a2e82-d0ca-0bb7-6f34-1d9c7b52aded),
  sections 3.2–3.3 (what the journal and the list need).
