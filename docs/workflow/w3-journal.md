---
step: W3
status: draft
last_checked: 2026-12-11
facts: [journal-quarterly, cumulative-accounting]
---

# W3 Keep the packaging journal

## In one sentence

Record, at least once a quarter, how many pieces of each product unit you
placed on the market and how.

## Who does this and when

The person who keeps the GPAIS records, from sales and purchase data. At least
**once a quarter**, and in time to check the summary before its deadline.

## Inputs

- Sales and dispatch data for the period, by article code.
- Purchase or import data, if you report imports.
- The product-unit list (W2), complete for every code you sold.

## Steps

1. Pull the period's quantities per article, per operation (for example sold
   in Lithuania, exported), per method of receipt (manufactured or imported).
2. Check every article code exists in the product-unit list. Add the missing
   ones first.
3. Enter one record per product unit, date, receipt method and operation:
    - date: the date of placing on the market; for summed data, the last day
      of the period;
    - quantity in **pieces**. Negative numbers are allowed for corrections,
      such as returns.
4. Add the document number and date where you have them. They make each
   record traceable.
5. Compare the journal's total pieces with your sales report for the same
   period before you move on.

## Cumulative records

A company that has not exceeded **5 tonnes** of single-use packaging in
previous years may keep cumulative (summed) records for flows other than
reusable non-deposit packaging. Recyclable and non-recyclable packaging are
then entered separately, in units and tonnes. See the guide's section 3.3.5
for the exact conditions.

## Worked example

*UAB Pavyzdys* sold 1 200 tea sets in Lithuania in Q1, all imported. One
record: `TEA-SET-01`, 31 March, imported, supply to the Lithuanian market,
1 200 pieces.

With the lines from [W2](w2-product-list.md):

| Material | Tonnes |
|---|---|
| Paper | 1 200 × (0.000042 + 0.000310 ÷ 12) = **0.0814** |
| Plastic | 1 200 × 0.000004 = **0.0048** |
| Total | **0.0862** |

In April, 40 sets came back. Pavyzdys recorded −40 pieces, which brings the
quarter's packaging to 0.083327 t.

A worksheet for this step: [Excel templates](../tools/templates.md).

## Common mistakes

- **Netting returns away silently.** Record them, so the journal matches the
  sales ledger.
- **One record for the whole year at year end.** The rule is at least
  quarterly, and the summary is approved per quarter.
- **Selling a code that is not on the list.** The record cannot be entered;
  fix the list first.

## Evidence to keep

- The sales or dispatch extract the quantities came from, as received, with
  the date you pulled it.
- Your reconciliation: journal pieces against sales pieces, per period.

## Sources

- GPAIS,
  [producers' and importers' guide (EN)](https://gpais.eu/documents/20143/2609924905/GII+producers+and+importers-EN_2025+02_final.pdf/9e1a2e82-d0ca-0bb7-6f34-1d9c7b52aded),
  sections 3.3 and 3.3.5.
