---
step: W6
status: draft
last_checked: 2026-12-11
facts: [combined-definition, combined-composition, combined-codes, combined-tax-line, ppwr-composite, product-list-fields]
---

# W6 Combined packaging (*kombinuota pakuotė*)

## In one sentence

Packaging whose layers of different materials cannot be pulled apart by hand is
recorded as **combined**, with its own type code and a composition in percent
that totals 100.

## Combined or composite? The test

| Question | Yes | No |
|---|---|---|
| Is the packaging made of two or more different materials? | Go on | Single-material packaging: an ordinary line |
| Can the materials be separated **by hand or by simple physical means**? | **Composite** (*sudėtinė*), e.g. a paper box with a plastic window you can tear out | **Combined** (*kombinuota*), e.g. a drinks carton, a coffee pouch of fused plastic and aluminium foil |

A composite package is not entered as combined: its parts are separate
materials, so describe them as separate packaging lines of the product unit.

## What GPAIS needs for a combined line

1. **The type code for combined packaging.** In the type list in force since
   1 January 2022 (CL130) combined packaging has its own codes, for example
   019 primary, 029 secondary (tertiary), 009 empty, and separate codes for
   reusable packaging and packaging used for own needs. Older codes (before
   2022) split it into paper-based and other.
2. **The composition in percent**, by material: glass, plastic, PET, paper or
   cardboard, ferrous metal, aluminium, wood or other. The percentages must
   total **100**. Take them from GPAIS's sample list of combined packaging or
   from the packaging manufacturer.
3. **A combined-packaging classifier entry** in GPAIS, when the general list
   does not fit or you use the same combined package on many products. Create
   it once, then assign it to every product unit that uses it. An entry that
   is already in use cannot be deleted.
4. Everything else as for any line ([W2](w2-product-list.md)): items per
   package, the weight of one whole package, category, single-use or reusable.

In the XML for bulk upload ([D4](../data-prep/d4-bulk-upload.md)) each material
is a `kombinuota` element with `medziaga` (classifier CL161) and `procentas`
(two decimals).

## Worked example

*UAB Pavyzdys* also sells ground coffee in a 12 g pouch made of fused plastic,
aluminium foil and paper. The supplier's declaration gives 70 % plastic, 20 %
aluminium and 10 % paper. One primary combined line: 0.000012 t, 1 item per
package, composition 70 / 20 / 10.

For 10 000 pouches:

| | Tonnes |
|---|---|
| Combined packaging, whole | 10 000 × 0.000012 = **0.12** |
| of which plastic (70 %) | 0.084 |
| of which aluminium (20 %) | 0.024 |
| of which paper (10 %) | 0.012 |

The whole weight is reported as combined packaging; the split shows what the
composition says it is made of. Recomputed by `tests/test_worked_examples.py`.

## Tax

The Law on Environmental Pollution Tax defines combined packaging as
multi-layer packaging made of several materials and gives it **its own line**
in the packaging waste tax rates. Check the current rate in the law before you
estimate the tax.

!!! info "The EU Regulation uses a slightly different test"
    Regulation (EU) 2025/40 calls such packaging *composite*: a unit of two or
    more materials that cannot be separated manually. A material that is an
    insignificant part of the unit, and in any case **no more than 5 %** of its
    mass, does not make it composite. This fact is marked *to verify* in the
    handbook until read in the Official Journal; the Lithuanian classification
    above is what GPAIS uses today.

## Common mistakes

- **Percentages that do not total 100.** GPAIS refuses them.
- **A combined package entered as plain paper** because paper is the largest
  share. It has its own type code.
- **A box with a removable window entered as combined.** It separates by hand.
- **Composition guessed.** Ask the packaging supplier for a declaration and
  keep it.

## Evidence to keep

- The supplier's declaration of composition, with the date.
- Your separability check: how you decided combined or composite.

## Sources

- Rules on the Management of Packaging and Packaging Waste (order No. 348),
  definitions and points 24.2–24.3:
  [e-seimas](https://e-seimas.lrs.lt/rs/legalact/TAD/TAIS.179369/format/ISO_PDF/).
- GPAIS,
  [producers' and importers' guide (EN)](https://gpais.eu/documents/20143/2609924905/GII+producers+and+importers-EN_2025+02_final.pdf/9e1a2e82-d0ca-0bb7-6f34-1d9c7b52aded),
  section 3.2.2.
- Žaliasis taškas, [Packaging types](https://www.zaliasistaskas.lt/pakuociu-rusys/)
  (combined and composite).
- Law on Environmental Pollution Tax, Article 2 and rates annex:
  [FAOLEX consolidated text](https://faolex.fao.org/docs/pdf/lit181600.pdf).
- GPAIS XML schemas `gpais-klasifikatoriai.xsd` (CL130, CL161) and
  `gpais-vvs-produktai.xsd` (`KombinuotaPakuote`).
- Regulation (EU) 2025/40, Article 3(1), point (24):
  [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2025/40/oj/eng).
