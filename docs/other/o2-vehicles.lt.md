---
step: O2
status: draft
last_checked: 2026-12-11
facts: [vehicles-flow, register-before-market]
---

# O2 Transporto priemonės

## Vienu sakiniu

Lengvųjų automobilių, lengvųjų krovininių automobilių ir triračių gamintojai bei
importuotojai GPAIS registruoja transporto priemonių srautą ir į sąrašą įtraukia
kiekvieną modelį su kategorija ir mase, be akumuliatoriaus.

## Kurios transporto priemonės

GPAIS registruojamos trys kategorijos:

| Kategorija | Kas tai |
|---|---|
| M1 | keleivinės transporto priemonės su ne mažiau kaip keturiais ratais ir ne daugiau kaip aštuoniomis sėdimomis vietomis, neskaitant vairuotojo |
| N1 | krovininės transporto priemonės su ne mažiau kaip keturiais ratais, kurių didžiausia masė – iki 3,5 t |
| Triratės | triratės motorinės transporto priemonės |

Esate gamintojas, jei transporto priemones gaminate arba verslo tikslais įvežate
į ES valstybę narę, importuotojas – jei jas įvežate iš kitos valstybės narės ir
verslo tikslais tiekiate Lietuvoje.

## Žingsniai

1. **Užregistruokite** transporto priemonių srautą **ne vėliau kaip 1 darbo
   diena iki** pirmo pardavimo ar eksporto.
2. **Pasirinkite individualų ar kolektyvinį būdą**; datų taisyklės tos pačios
   kaip alyvoms ([O1](o1-oils.md)).
3. **Įtraukite kiekvieną modelį**: kodas, pavadinimas, kategorija ir **masė
   tonomis**, ne kilogramais.
4. **Akumuliatoriaus į masę neįskaičiuokite**, o baterijas registruokite kaip
   atskirą srautą ([B1](../batteries/b1-batteries.md)).
5. **Pakeitimus praneškite** per **10 darbo dienų**.

## Pavyzdys

*UAB Pavyzdys* importuoja lengvąjį krovininį automobilį (N1), sveriantį
1 640 kg, su 22 kg starterio akumuliatoriumi. Masė GPAIS: 1 640 − 22 = 1 618 kg
= **1,618 t**; akumuliatorius – SLI baterija. Perskaičiuoja
`tests/test_worked_examples.py`.

## Dažnos klaidos

- **Kilogramai masės laukelyje.** GPAIS reikia tonų.
- **Akumuliatorius paliktas transporto priemonės masėje.** Tai atskiras srautas.
- **Triratė praleidžiama**, nes maža: tai GPAIS kategorija.

## Šaltiniai

- GPAIS,
  [gamintojų ir importuotojų vadovas (EN)](https://gpais.eu/documents/20143/2609924905/GII+producers+and+importers-EN_2025+02_final.pdf/9e1a2e82-d0ca-0bb7-6f34-1d9c7b52aded),
  2.5 skyrius.
