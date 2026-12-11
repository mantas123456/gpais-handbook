---
step: O1
status: draft
last_checked: 2026-12-11
facts: [oils-flow, register-before-market]
---

# O1 Oils (*alyvos*)

## In one sentence

Producers and importers of lubricating and industrial oils register the oil
flow in GPAIS, list each product with its oil type and weight, and keep the
records like any other product flow.

## Is it oil in GPAIS's sense?

Mineral, semi-synthetic or synthetic **lubricating or industrial oil**. You are
a producer if you make it in Lithuania, an importer if you bring it in from
another state, including other EU countries.

## The six oil types (from 1 June 2021)

| Type | Liability mode |
|---|---|
| Engine and gearbox oils | individually or collectively |
| Industrial oils | individually or collectively |
| Industrial oil (emulsion only) | individually or collectively |
| Biodegradable (vegetable-based) | none: it is used up in use |
| Two-stroke engine oil | none: it is used up in use |
| Other oils | individually or collectively |

## Steps

1. **Register** the oil flow **at least one working day before** your first
   sale or export.
2. **Choose individually or collectively** for each type that takes a liability
   mode. The "from" date is the day the contract starts to be valid, not the
   day it was signed, and periods must not overlap.
3. **List each product**: code, name, oil type, **weight in tonnes to six
   decimals**, packaging link. New products **within 5 working days**.
4. **Link the packaging.** A 5 l canister is packaging too: register the
   packaging flow ([W1](../workflow/w1-register.md)).
5. **Report changes** within **10 working days**.

## Worked example

*UAB Pavyzdys* imports a 5 l canister of engine oil. 5 l × 0.87 kg/l (the
supplier's density) = 4.350 kg of oil = **0.004350 t** per product; the canister
itself is a packaging line. 800 canisters in a quarter carry **3.48 t** of
engine oil. Recomputed by `tests/test_worked_examples.py`.

## Common mistakes

- **Litres in the weight field.** GPAIS wants tonnes: multiply by the density.
- **The canister weight added to the oil.** The canister is packaging.
- **A liability mode chosen for two-stroke oil.** It takes none.

## Sources

- GPAIS,
  [producers' and importers' guide (EN)](https://gpais.eu/documents/20143/2609924905/GII+producers+and+importers-EN_2025+02_final.pdf/9e1a2e82-d0ca-0bb7-6f34-1d9c7b52aded),
  section 2.4.
