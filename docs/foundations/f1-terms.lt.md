---
step: F1
status: draft
last_checked: 2026-12-11
facts: [product-list-fields, journal-quarterly, packaging-codes-2022]
---

# F1 GPAIS sąvokos

GPAIS ekranai ir failai yra lietuvių kalba. Kur laukas turi pavadinimą GPAIS
paskelbtose XML schemose (naudojamose masiniam įkėlimui, žr.
[D4](../data-prep/d4-bulk-upload.md)), jis nurodomas tiksliai taip, kaip
parašyta schemoje.

## Sąvadas ir sąrašai

**Gamintojų ir importuotojų sąvadas**
: Viešas įmonių, turinčių gaminių pareigų, sąrašas. Jūsų įraše nurodyti
  gaminių srautai, vykdoma veikla ir būdas, kuriuo vykdote užduotis.

**Prekinis vienetas**
: Vienas parduodamas dalykas, kaip jį žino jūsų apskaita: prekės kodas su
  pakuotėmis. Kodas turi sutapti su kodu jūsų apskaitoje.

**Prekinių vienetų sąrašas**
: Visi jūsų tiekti prekiniai vienetai, kiekvienas su pakuočių eilutėmis ir
  galiojimo datomis. GPAIS jį leidžia eksportuoti į Excel.

**Pakuotės eilutė**
: Viena pakuotės rūšis viename prekiniame vienete: dėžutė, plėvelė,
  transportinė dėžė.

## Pakuotės eilutės laukai

**Kiek vienetų pakuotėje** (XML `kiekisPakuoteje`)
: Kiek prekinių vienetų **telpa vienoje pakuotėje**. Transportinėje dėžėje su
  12 rinkinių – 12. Dėžutėje aplink vieną rinkinį – 1. Tai nėra „pakuočių
  skaičius vienam vienetui“.

**Vienos pakuotės svoris, t** (XML `svoris`)
: Tonomis, **šešių skaitmenų po kablelio** tikslumu, taigi mažiausias žingsnis –
  vienas gramas.

**Kategorija** (XML `kategorija`, klasifikatorius CL138)
: Pirminė, antrinė arba tretinė.

**Rūšis** (XML `rusis`, klasifikatorius CL130)
: Medžiaga ir naudojimas kartu: pavyzdžiui, popierinė vienkartinė
  neužstatinė. Kodų sąrašo formatas pasikeitė **2022 m. sausio 1 d.**, todėl
  kodas visada skaitomas su data, nuo kurios jis taikomas.

**Perdirbama** (XML `perdirbama`) ir **vienkartinė** (XML `vienkartine`)
: Perdirbamumas klausiamas tik vienkartinėms pakuotėms.

## Apskaita ir ataskaitos

**Žurnalas** (XML `irasuSarasas` su `irasas` įrašais)
: Vienas įrašas vienam prekiniam vienetui, datai, gavimo būdui ir veiklos
  būdui, su kiekiu vienetais. Pildomas bent kartą per ketvirtį.

**Gavimo būdas** (XML `gavimoBudas`, klasifikatorius CL140)
: Pagaminta ar importuota; registruotoms daugkartinėms pakuotėms – „grąžinta“.

**Veiklos būdas** (XML `veiklosBudas`, klasifikatorius CL118)
: Kas nutiko prekėms: pasirenkama iš jūsų sąvado įraše nurodytų veiklų,
  pavyzdžiui, tiekimas Lietuvos rinkai ar eksportas.

**Suvestinė**
: GPAIS susumuoja ketvirčio žurnalą į tonas pagal pakuočių rūšį. Jūs
  patikrinate ir patvirtinate.

**Metinė ataskaita**
: Metų pakuotės, suformuotos iš keturių suvestinių ir pateiktos institucijai.

## Kaip vienetai virsta tonomis

GPAIS saugo vienos pakuotės svorį ir vienetų skaičių pakuotėje, o žurnale
nurodote vienetus. Kiekvienai pakuotės eilutei:

> tonos = vienetai × vienos pakuotės svoris ÷ vienetų skaičius pakuotėje

Vadovas apvalina tik rodydamas skaičių, niekada tarpiniuose žingsniuose.
Pavyzdys – [W2](../workflow/w2-product-list.md).

## Šaltiniai

- GPAIS XML schemos `gpais-vvs-produktai.xsd` ir `gpais-vvs-zurnalas.xsd`
  (duomenų mainai, VVS): elementų pavadinimai, kaip nurodyta aukščiau.
- GPAIS,
  [gamintojų ir importuotojų vadovas (EN)](https://gpais.eu/documents/20143/2609924905/GII+producers+and+importers-EN_2025+02_final.pdf/9e1a2e82-d0ca-0bb7-6f34-1d9c7b52aded),
  3.2 ir 3.3 skyriai.
