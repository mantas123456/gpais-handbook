---
step: O1
status: draft
last_checked: 2026-12-11
facts: [oils-flow, register-before-market]
---

# O1 Alyvos

## Vienu sakiniu

Tepalinių ir pramoninių alyvų gamintojai ir importuotojai GPAIS registruoja
alyvų srautą, į sąrašą įtraukia kiekvieną produktą su alyvos rūšimi ir svoriu ir
veda apskaitą kaip ir kitiems gaminių srautams.

## Ar tai alyva GPAIS prasme?

Mineralinė, pusiau sintetinė ar sintetinė **tepalinė arba pramoninė alyva**.
Esate gamintojas, jei ją gaminate Lietuvoje, importuotojas – jei įvežate iš
kitos valstybės, įskaitant kitas ES šalis.

## Šešios alyvų rūšys (nuo 2021 m. birželio 1 d.)

| Rūšis | Atsakomybės būdas |
|---|---|
| Variklių ir transmisinės alyvos | individualiai arba kolektyviai |
| Pramoninės alyvos | individualiai arba kolektyviai |
| Pramoninė alyva (tik emulsija) | individualiai arba kolektyviai |
| Biologiškai skaidi (augalinė) | nenurodomas: sunaudojama veiklos metu |
| Dvitakčių variklių alyva | nenurodomas: sunaudojama veiklos metu |
| Kitos alyvos | individualiai arba kolektyviai |

## Žingsniai

1. **Užregistruokite** alyvų srautą **ne vėliau kaip 1 darbo diena iki**
   pirmo pardavimo ar eksporto.
2. **Pasirinkite individualų ar kolektyvinį būdą** kiekvienai rūšiai, kuriai
   jis taikomas. Data „nuo“ – sutarties galiojimo pradžia, ne pasirašymo diena;
   laikotarpiai negali persidengti.
3. **Įtraukite kiekvieną produktą**: kodas, pavadinimas, alyvos rūšis,
   **svoris tonomis su šešiais skaitmenimis po kablelio**, pakuotės nuoroda.
   Naujus produktus – **per 5 darbo dienas**.
4. **Susiekite pakuotę.** 5 l kanistras taip pat yra pakuotė: užregistruokite
   pakuočių srautą ([W1](../workflow/w1-register.md)).
5. **Pakeitimus praneškite** per **10 darbo dienų**.

## Pavyzdys

*UAB Pavyzdys* importuoja 5 l variklių alyvos kanistrą. 5 l × 0,87 kg/l
(tiekėjo nurodytas tankis) = 4,350 kg alyvos = **0,004350 t** produktui; pats
kanistras yra pakuotės eilutė. 800 kanistrų per ketvirtį – **3,48 t** variklių
alyvos. Perskaičiuoja `tests/test_worked_examples.py`.

## Dažnos klaidos

- **Litrai svorio laukelyje.** GPAIS reikia tonų: padauginkite iš tankio.
- **Kanistro svoris pridedamas prie alyvos.** Kanistras – pakuotė.
- **Dvitakčių variklių alyvai pasirenkamas atsakomybės būdas.** Jis
  nenurodomas.

## Šaltiniai

- GPAIS,
  [gamintojų ir importuotojų vadovas (EN)](https://gpais.eu/documents/20143/2609924905/GII+producers+and+importers-EN_2025+02_final.pdf/9e1a2e82-d0ca-0bb7-6f34-1d9c7b52aded),
  2.4 skyrius.
