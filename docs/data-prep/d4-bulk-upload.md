---
step: D4
status: draft
last_checked: 2026-12-11
facts: [vvs-import]
---

# D4 Bulk upload: XML and the VVS interface

## In one sentence

Instead of typing records, a company (or its service provider) can upload the
product-unit list and the journal as XML through GPAIS's data exchange
interface, **VVS**.

## What there is

- Two XML schemas published by GPAIS:
    - **products** (`gpais-vvs-produktai.xsd`, namespace
      `urn:x-gpais:vvs:produktai`): product units and their packaging lines,
      with elements such as `kategorija`, `rusis`, `kiekisPakuoteje`,
      `perdirbama`, `vienkartine` and `svoris`;
    - **journal** (`gpais-vvs-zurnalas.xsd`, namespace
      `urn:x-gpais:vvs:zurnalas`): a list of records (`irasas`), each with the
      product code, the date of supply, `gavimoBudas` (receipt method,
      classifier CL140), `veiklosBudas` (operation, classifier CL118) and
      `kiekis` (pieces).
- The [VVS user manual (EN)](https://gpais.eu/documents/20143/28915/VVS%20vartotojo%20vadovas%20(EN).pdf),
  which shows the import and its results page.

## Steps

1. Build the XML from your prepared data, using the schemas.
2. Validate it against the schema before you send it.
3. Upload products first, then the journal: a record for an unknown product
   fails.
4. Read the import results in VVS.
5. Export the journal from GPAIS afterwards and compare it, record by record,
   with what you sent. Only then call the quarter done.

## Two warnings from practice

- **Schema-valid is not registry-valid.** Several fields are typed as free
  text in the schema (dates, some quantities), so a file can pass the schema
  and still be refused, or worse, accepted with a wrong value.
- **Record ids update.** A journal record carries an id; uploading a record
  with an id GPAIS already holds **changes** that record. Keep a register of
  ids per company and never derive them from row numbers or counters.

## Sources

- GPAIS, [VVS user manual (EN)](https://gpais.eu/documents/20143/28915/VVS%20vartotojo%20vadovas%20(EN).pdf).
- GPAIS XML schemas `gpais-vvs-produktai.xsd`, `gpais-vvs-zurnalas.xsd`,
  `gpais-klasifikatoriai.xsd` (available from GPAIS's help pages).
