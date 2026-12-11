---
step: O2
status: draft
last_checked: 2026-12-11
facts: [vehicles-flow, register-before-market]
---

# O2 Vehicles (*transporto priemonės*)

## In one sentence

Producers and importers of passenger cars, light vans and three-wheelers
register the vehicle flow in GPAIS and list each model with its category and
mass, without the battery.

## Which vehicles

GPAIS registers three categories:

| Category | What it is |
|---|---|
| M1 | passenger vehicles with at least four wheels and up to eight seats besides the driver's |
| N1 | goods vehicles with at least four wheels and a maximum mass of 3.5 t |
| Three-wheel | three-wheeled motor vehicles |

You are a producer if you make vehicles or import them into an EU Member State
for business, an importer if you bring them from another Member State and make
them available in Lithuania for business.

## Steps

1. **Register** the vehicle flow **at least one working day before** your
   first sale or export.
2. **Choose individually or collectively**; the same date rules as for oils
   ([O1](o1-oils.md)).
3. **List each model**: code, name, category and **mass in tonnes**, not
   kilograms.
4. **Leave the battery out of the mass** and register batteries as their own
   flow ([B1](../batteries/b1-batteries.md)).
5. **Report changes** within **10 working days**.

## Worked example

*UAB Pavyzdys* imports a light van (N1) of 1 640 kg with a 22 kg starter
battery. Vehicle mass in GPAIS: 1 640 − 22 = 1 618 kg = **1.618 t**; the
battery is an SLI battery. Recomputed by `tests/test_worked_examples.py`.

## Common mistakes

- **Kilograms in the mass field.** GPAIS wants tonnes.
- **Battery left in the vehicle mass.** It is a separate flow.
- **A three-wheeler left out** because it is small: it is a GPAIS category.

## Sources

- GPAIS,
  [producers' and importers' guide (EN)](https://gpais.eu/documents/20143/2609924905/GII+producers+and+importers-EN_2025+02_final.pdf/9e1a2e82-d0ca-0bb7-6f34-1d9c7b52aded),
  section 2.5.
