---
step: D2
status: draft
last_checked: 2026-12-11
facts: [product-list-fields, packaging-codes-2022, product-list-5-days]
---

# D2 Matching sales to packaging

## In one sentence

Every sold product must find its packaging lines in the product-unit list valid
on the sale date; a product that does not is stopped, not dropped.

## Start from GPAIS's own list

GPAIS can export the company's product-unit list to Excel. That export is the
best starting point for the packaging table: it is what the register holds,
with each unit's and each line's start and end dates. Import it rather than
retyping it, and keep the file as evidence.

## Steps

1. Import the latest product-unit list export. Each line keeps its dates.
2. For each aggregated sale, look up the product code **as of the sale date**,
   not today.
3. Attach every packaging line valid on that date. Compute tonnes per line as
   pieces × weight of one package ÷ items per package.
4. If a product is not found, **stop** and list it for review:
    - a client code that maps to a GPAIS code (a code map);
    - a new product that needs a product-unit entry (within 5 working days of
      its first supply);
    - a product registered with no packaging lines, which would report zero.
5. Record each decision with who made it and why, and use it in later
   quarters until it is taken back.

## Common mistakes

- **Matching on today's list.** A packaging change in May must not rewrite
  March.
- **Treating "registered but no packaging" as done.** It reports nothing.
- **Reading type codes without their date.** The format changed on
  1 January 2022 and some labels were reused.

## Evidence to keep

- The product-unit list export used, by file hash.
- The decision log: product, decision, person, date, reason.

## Sources

- GPAIS,
  [producers' and importers' guide (EN)](https://gpais.eu/documents/20143/2609924905/GII+producers+and+importers-EN_2025+02_final.pdf/9e1a2e82-d0ca-0bb7-6f34-1d9c7b52aded),
  sections 2.1.4 (export) and 3.2.
