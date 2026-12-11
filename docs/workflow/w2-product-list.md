---
step: W2
status: draft
last_checked: 2026-12-11
facts: [product-list-5-days, product-list-fields, packaging-codes-2022]
---

# W2 Build and keep the product-unit list

## In one sentence

Describe every product unit you sell by its packaging, line by line, so GPAIS
can turn the pieces in your journal into tonnes.

## Who does this and when

Whoever knows the packaging: purchasing, quality or the product team, with the
person who keeps the journal. A new unit must be in the list **within 5 working
days** of being supplied or exported (single-use deposit packaging: 5 working
days *before*).

## Inputs

- Your article list with codes **exactly as in your accounts**.
- For each article, its packaging: what it is, its material, and its weight.
  Weigh it if the supplier cannot tell you; record how you got the number.
- How many articles each package holds.

## Steps

1. Create the product unit with its code, name and the date it is supplied
   from. GPAIS will refuse journal entries dated before that date.
2. Add one **packaging line** per kind of packaging. For each line enter:
    - category: primary, secondary or tertiary;
    - type (material and use) from GPAIS's list;
    - **items per package**: how many sales items one package holds;
    - **weight of one package** in tonnes, six decimal places;
    - recyclable or not, for single-use packaging.
3. When the packaging changes, end the old line and add a new one from the
   change date. Do not overwrite the old weight: the past stays as it was.
4. When you stop selling a unit, set its end date only when you know it
   stopped.
5. Export the list to Excel after each change and keep the file.

## Worked example

*UAB Pavyzdys* (a made-up company) sells a tea set, code `TEA-SET-01`.

| Packaging line | Category | Material | Items per package | Weight of one package, t |
|---|---|---|---|---|
| Carton box | primary | paper | 1 | 0.000042 |
| Film wrap | primary | plastic | 1 | 0.000004 |
| Shipping carton | secondary | paper | 12 | 0.000310 |

The shipping carton holds 12 sets, so each set carries a twelfth of it:
0.000310 ÷ 12 = 0.0000258 t. Per set the packaging is
42 g + 4 g + 25.83 g = **71.83 g**.

Note the film: it weighs 3.5 g, but GPAIS takes six decimals of a tonne, so
the smallest step is 1 g. Pavyzdys weighed ten wraps (35 g) and recorded
4 g, noting the rounding.

Every number here is recomputed by `tests/test_worked_examples.py`. Try your
own in the [tonnes calculator](../tools/tonnes-calculator.md).

A worksheet for this step: [Excel templates](../tools/templates.md).

## Common mistakes

- **Items per package read the wrong way round.** It is how many items one
  package holds. A carton of 12 is `12`, not `1/12`.
- **Kilograms in the tonnes field.** 42 g is 0.000042 t.
- **Editing the weight of a line that has history.** Past quarters were
  filed with the old weight. End the line and start a new one.
- **Reading a type code without its date.** The code list changed format on
  1 January 2022.

## Evidence to keep

- Supplier specifications or your own weighing record (scale, date, sample
  size), per line.
- The exported product-unit list after each change.

## Sources

- GPAIS,
  [producers' and importers' guide (EN)](https://gpais.eu/documents/20143/2609924905/GII+producers+and+importers-EN_2025+02_final.pdf/9e1a2e82-d0ca-0bb7-6f34-1d9c7b52aded),
  sections 2.1.2–2.1.4 and 3.2.
