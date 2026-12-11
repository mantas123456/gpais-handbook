---
step: F1
status: draft
last_checked: 2026-12-11
facts: [product-list-fields, journal-quarterly, packaging-codes-2022]
---

# F1 The words GPAIS uses

GPAIS screens and files are in Lithuanian. This handbook keeps the Lithuanian
term next to an English gloss. Where a field has a name in GPAIS's published
XML schemas (used for bulk upload, see [D4](../data-prep/d4-bulk-upload.md)),
that name is given too, exactly as the schema spells it.

## The register and the lists

**Register of Producers and Importers** (*Gamintojų ir importuotojų sąvadas*)
: The public list of companies with product duties. Your entry names your
  product flows, the activities you carry out and how you meet your targets.

**Product unit, sales unit** (*prekinis vienetas*)
: One thing you sell, as your own accounts know it: an article number with its
  packaging. The code must match the code in your accounts.

**Product-unit list** (*prekinių vienetų sąrašas*)
: Every product unit you have supplied, each with its packaging lines and the
  dates it is valid. GPAIS can export it to Excel.

**Packaging line** (*pakuotė* within a product unit)
: One kind of packaging on one product unit: a box, a film, a shipping carton.

## The fields of a packaging line

**Items per package** (XML `kiekisPakuoteje`)
: How many sales items **one package holds**. A shipping carton with 12 sets
  in it has 12. A box around one set has 1. It is not "packages per item".

**Weight of one package, t** (XML `svoris`)
: In tonnes to **six decimal places**, so the smallest step is one gram.

**Category** (XML `kategorija`, classifier CL138)
: Primary, secondary or tertiary.

**Type** (XML `rusis`, classifier CL130)
: Material and use together: for example paper single-use non-deposit. The
  code list changed format on **1 January 2022**, so a code is always read with
  the date it applies from.

**Recyclable** (XML `perdirbama`) and **single-use** (XML `vienkartine`)
: Recyclability is asked only for single-use packaging.

## Records and reports

**Journal** (*žurnalas*; XML `irasuSarasas` of `irasas` records)
: One record per product unit, date, method of receipt and method of
  operation, with a quantity in pieces. Filled in at least quarterly.

**Method of receipt** (XML `gavimoBudas`, classifier CL140)
: Manufactured or imported; "returned" for registered reusable packaging.

**Method of operation** (XML `veiklosBudas`, classifier CL118)
: What happened to the goods: chosen from the activities in your register
  entry, for example supply to the Lithuanian market or export.

**Quarterly summary** (*suvestinė*)
: GPAIS sums the quarter's journal into tonnes per packaging type. You check
  and approve it.

**Annual report** (*metinė ataskaita*)
: The year's packaging, formed from the four summaries and submitted to the
  authority.

## How pieces become tonnes

GPAIS stores weight per package and items per package, and your journal gives
pieces. For each packaging line:

> tonnes = pieces × weight of one package ÷ items per package

The handbook rounds only when it shows a number, never in between. A worked
example is in [W2](../workflow/w2-product-list.md).

## Sources

- GPAIS XML schemas `gpais-vvs-produktai.xsd` and `gpais-vvs-zurnalas.xsd`
  (data exchange, VVS): element names as quoted above.

- GPAIS,
  [producers' and importers' guide (EN)](https://gpais.eu/documents/20143/2609924905/GII+producers+and+importers-EN_2025+02_final.pdf/9e1a2e82-d0ca-0bb7-6f34-1d9c7b52aded),
  sections 3.2 and 3.3.
