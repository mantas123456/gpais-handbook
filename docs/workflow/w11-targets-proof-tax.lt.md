---
step: W11
status: draft
last_checked: 2026-12-11
facts: [pkg-targets, pkg-recycling-only-2025, pkg-proof-documents, pkg-tax-half-tonne, combined-tax-line]
---

# W11 Užduotys, įrodantys dokumentai ir mokestis

## Vienu sakiniu

Kiekvienos rinkai pateiktos medžiagos dalis turi būti perdirbta; tai įrodote
sutvarkymą įrodančiais dokumentais, o už neįrodytą dalį mokate mokestį už
aplinkos teršimą.

## Užduotys

Perdirbimo užduotys, skaičiuojant nuo Lietuvos rinkai tiekto pakuočių kiekio
(Vyriausybės nutarimas Nr. 1168):

| Medžiaga | Nuo 2025 m. | Nuo 2030 m. |
|---|---|---|
| Stiklas | 70 % | 75 % |
| Plastikas | 65 % | 70 % |
| PET | 65 % | 70 % |
| Kombinuota | 30 % | 35 % |
| Juodieji metalai | 75 % | 85 % |
| Aliuminis | 55 % | 65 % |
| Popierius ir kartonas | 83 % | 85 % |
| Mediena | 35 % | 37 % |
| Kita | 25 % | 27 % |

Nuo **2025 m. sausio 1 d.** skaičiuojamas tik **perdirbimas**; pakuočių atliekų
deginimas energijai gauti užduoties nebevykdo.

## Įrodantys dokumentai

Perdirbimas įrodomas **pakuočių atliekų sutvarkymą įrodančiais dokumentais**,
kuriuos pagal įsakymą Nr. D1-359 išrašo perdirbėjai ir surinkėjai. Jei esate
organizacijos narys, ji juos surenka ir perduoda jums; GPAIS jie tvarkomi skiltyje
GII apskaita, įrodantys dokumentai.

## Mokestis

- Mokestis už aplinkos teršimą pakuočių atliekomis mokamas už tai, ko
  nepadengia užduotys ir įrodantys dokumentai. Nuo 2025 m. lengvata už perdirbtą
  kiekį taikoma visoms medžiagoms, o net įvykdžius PET, plastikinių ir
  kombinuotų pakuočių minimalias užduotis, **už likusį neperdirbtą kiekį
  mokamas mokestis**.
- Kombinuotos pakuotės turi **atskirą tarifo eilutę**
  ([W6](w6-combined-packaging.md)).
- Smulkus tiekėjas, per metus pateikiantis **ne daugiau kaip 0,5 t** pripildytų
  vienkartinių neužstatinių pakuočių, gali būti atleistas nuo mokesčio, jei
  atitinka kitas įstatymo sąlygas.
- Deklaruokite ir sumokėkite iki **vasario 15 d.** ([G2](../start-here/g2-calendar.md)).

## Pavyzdys

*UAB Pavyzdys* per I ketvirtį pateikė rinkai 0,0814 t popierinių pakuočių
([W3](w3-journal.md)). Esant 2025 m. užduočiai 83 %, įrodantys dokumentai šiam
kiekiui turi padengti 0,0814 × 0,83 = **0,0676 t** perdirbtų popierinių
pakuočių. Perskaičiuoja `tests/test_worked_examples.py`.

Vien arbatos rinkiniai ir kavos pakeliai per metus sudaro apie 0,8 t
vienkartinių pakuočių, todėl 0,5 t smulkaus tiekėjo lengvata jai netaikoma.

## Dažnos klaidos

- **Manoma, kad organizacijos mokestis padengia mokestį už aplinkos teršimą.**
  Jis padengia tai, ką padengia organizacijos įrodantys dokumentai;
  patikrinkite, ar dokumentai atitinka jūsų tonas.
- **Po 2024 m. skaičiuojamas energijos gavimas.** Skaičiuojamas tik perdirbimas.

## Šaltiniai

- Vyriausybės nutarimas Nr. 1168, užduotys, kaip jas skelbia
  [Aplinkos apsaugos agentūra](https://aaa.lrv.lt/lt/veiklos-sritys/atliekos/gamintojams-ir-importuotojams/apmokestinamuju-gaminiu-ir-pakuociu-atlieku-naudojimo-ir-ar-perdirbimo-uzduotys/).
- Aplinkos ministerija,
  [mokesčių pakeitimai nuo 2025 m. sausio 1 d.](https://am.lrv.lt/lt/naujienos/nuo-2025-m-sausio-1-d-isigalios-pakuociu-gamintojams-ir-importuotojams-aktualus-mokestiniai-pakeitimai/).
- Įsakymas Nr. D1-359:
  [e-seimas](https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.449166/asr).
- Valstybinė mokesčių inspekcija,
  [mokestis už aplinkos teršimą](https://www.vmi.lt/evmi/mokestis-uz-aplinkos-tersima1).
- Mokesčio už aplinkos teršimą įstatymas, tarifų priedas:
  [FAOLEX suvestinė redakcija](https://faolex.fao.org/docs/pdf/lit181600.pdf).
