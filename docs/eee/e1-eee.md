---
step: E1
status: draft
last_checked: 2026-12-11
facts: [eee-law, eee-register, eee-categories, eee-product-list, eee-journal-deadlines, eee-weee-2026]
---

# E1 Electrical and electronic equipment (EEĮ)

## In one sentence

If you make or import electrical and electronic equipment (*elektros ir
elektroninė įranga*, EEĮ) for the Lithuanian market, you register it in GPAIS
by category, list every item with its weight, and keep a quarterly journal much
like the packaging one.

Unlike batteries ([B1](../batteries/b1-batteries.md)), EEĮ records are **still
kept in GPAIS**.

## The six categories

Register and list equipment in the category it belongs to. The exact
definitions are in the Rules on the Management of EEE; GPAIS uses these six:

| Category | Typical examples |
|---|---|
| Temperature exchange equipment | fridges, freezers, air conditioners, heat pumps |
| Screens and monitors (over 100 cm²) | TVs, monitors, laptops, tablets |
| Lamps | LED and fluorescent lamps |
| Large equipment | washing machines, cookers, large photovoltaic panels |
| Small equipment | vacuum cleaners, kettles, toys with electronics |
| Small IT and telecommunication equipment | phones, routers, printers |

Each item is also **household** (*buitinė*) or **non-household**
(*nebuitinė*) equipment. The choice matters: individual compliance for
household equipment needs a financial guarantee.

## Steps

1. **Register** in the Register of Producers and Importers **at least one
   working day before** your first sale or export. For each category give
   household or non-household, the start date and a planned yearly quantity.
   The Agency assesses the application before it is accepted.
2. **Choose how you meet your targets**: individually (household equipment
   needs a bank guarantee or surety insurance, entered with the date it starts
   to be valid) or collectively through a licensed organisation. Periods of
   responsibility must not overlap by a single day.
3. **Build the EEĮ product list**: code, name, household or not, category and
   **weight in tonnes to six decimals, without batteries**. Add new items
   **within 5 working days** of supplying them.
4. **Link packaging.** If an item's packaging is linked in the list, you must
   also be registered for packaging, and the packaging records follow from the
   EEĮ journal.
5. **Record batteries separately.** A battery inside the equipment is left out
   of the EEĮ weight and counted as a battery
   ([B1](../batteries/b1-batteries.md)).
6. **Fill in the journal at least once a quarter** and approve the quarter's
   summary **within 30 calendar days**.
7. **Annual report**: formed within 30 and submitted within 50 calendar days of
   year end *(to verify for EEĮ in the consolidated rules)*.
8. **Report changes** to your registration within **10 working days**.

## Worked example

*UAB Pavyzdys* starts importing an electric kettle (small equipment, household)
that weighs 1.180 kg and has no battery. Its list entry: category small
equipment, household, weight **0.001180 t**. It sells
2 500 kettles in Q1: 2 500 × 0.001180 = **2.95 t** of small household equipment.

A cordless model weighs 1.250 kg including a 0.070 kg battery. Its EEĮ weight
is 1.250 − 0.070 = 1.180 kg (**0.001180 t**); the battery is recorded as a
portable battery. Both numbers are recomputed by `tests/test_worked_examples.py`.

## Common mistakes

- **Weight with the battery.** EEĮ weight excludes batteries and accumulators.
- **Household equipment entered as non-household** to avoid the guarantee. The
  category follows who the equipment is for, not the paperwork.
- **Forgetting the packaging registration** when packaging is linked.
- **Editing an item after its summary is formed.** Set the journal back to
  preparation first.

## Coming changes

The amendments adopted in July 2026 also set when financing starts for
photovoltaic panels and other equipment newly brought under the WEEE rules.
The release gave no date *(to verify)*.

## Evidence to keep

- Category and household decision per model, with the datasheet.
- Weights with and without battery, and how you got them.
- The guarantee or organisation contract with its validity dates.

## Sources

- Law on Waste Management, Articles 34(1)–34(3); Environmental Protection
  Agency, [Producers and importers](https://aaa.lrv.lt/lt/veiklos-sritys/atliekos/gamintojams-ir-importuotojams/).
- GPAIS,
  [producers' and importers' guide (EN)](https://gpais.eu/documents/20143/2609924905/GII+producers+and+importers-EN_2025+02_final.pdf/9e1a2e82-d0ca-0bb7-6f34-1d9c7b52aded),
  sections 2.3.1–2.3.4.
- Order No. D1-290, point 4.3:
  [e-seimas](https://e-seimas.lrs.lt/rs/legalact/TAD/1344e670a9a511e7a65c90dfe4655c64/).
- EEE producer organisation guidance (2022):
  [epa.lt](https://www.epa.lt/wp-content/uploads/2022/09/METODIN%C4%96-MED%C5%BDIAGA-1.pdf).
- Ministry of Environment release, 8 July 2026, as republished by
  [elektronika.lt](https://www.elektronika.lt/naujienos/ivykiai/101716/priimti-aplinkos-ministerijos-siulyti-pokyciai-del-bateriju-atlieku-reguliavimo).
