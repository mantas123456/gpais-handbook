---
step: D4
status: draft
last_checked: 2026-12-11
facts: [vvs-import]
---

# D4 Masinis įkėlimas: XML ir VVS sąsaja

## Vienu sakiniu

Užuot vedusi įrašus ranka, įmonė (ar jos paslaugų teikėjas) gali įkelti
prekinių vienetų sąrašą ir žurnalą XML formatu per GPAIS duomenų mainų sąsają
**VVS**.

## Kas yra

- Dvi GPAIS paskelbtos XML schemos:
    - **produktai** (`gpais-vvs-produktai.xsd`, vardų erdvė
      `urn:x-gpais:vvs:produktai`): prekiniai vienetai ir jų pakuočių eilutės,
      su elementais `kategorija`, `rusis`, `kiekisPakuoteje`, `perdirbama`,
      `vienkartine` ir `svoris`;
    - **žurnalas** (`gpais-vvs-zurnalas.xsd`, vardų erdvė
      `urn:x-gpais:vvs:zurnalas`): įrašų (`irasas`) sąrašas, kiekviename –
      produkto kodas, tiekimo data, `gavimoBudas` (klasifikatorius CL140),
      `veiklosBudas` (klasifikatorius CL118) ir `kiekis` (vienetai).
- [VVS naudotojo vadovas (EN)](https://gpais.eu/documents/20143/28915/VVS%20vartotojo%20vadovas%20(EN).pdf),
  kuriame parodytas importas ir jo rezultatų puslapis.

## Žingsniai

1. Parenkite XML iš paruoštų duomenų pagal schemas.
2. Prieš siųsdami patikrinkite jį pagal schemą.
3. Pirmiausia įkelkite produktus, tada žurnalą: įrašas nežinomam produktui
   nepavyks.
4. Perskaitykite importo rezultatus VVS.
5. Po to eksportuokite žurnalą iš GPAIS ir palyginkite jį su išsiųstu, įrašą
   po įrašo. Tik tada ketvirtis baigtas.

## Du praktikos įspėjimai

- **Atitikti schemą nereiškia būti priimtam registre.** Keli laukai schemoje
  apibrėžti kaip laisvas tekstas (datos, kai kurie kiekiai), todėl failas gali
  atitikti schemą ir vis tiek būti atmestas arba, dar blogiau, priimtas su
  neteisinga reikšme.
- **Įrašų identifikatoriai atnaujina.** Žurnalo įrašas turi identifikatorių;
  įkėlus įrašą su identifikatoriumi, kurį GPAIS jau turi, tas įrašas
  **pakeičiamas**. Veskite identifikatorių registrą kiekvienai įmonei ir niekada
  jų negaukite iš eilučių numerių ar skaitiklių.

## Šaltiniai

- GPAIS, [VVS naudotojo vadovas (EN)](https://gpais.eu/documents/20143/28915/VVS%20vartotojo%20vadovas%20(EN).pdf).
- GPAIS XML schemos `gpais-vvs-produktai.xsd`, `gpais-vvs-zurnalas.xsd`,
  `gpais-klasifikatoriai.xsd` (prieinamos GPAIS pagalbos puslapiuose).
