---
step: W2
status: draft
last_checked: 2026-12-11
facts: [product-list-5-days, product-list-fields, packaging-codes-2022]
---

# W2 Prekinių vienetų sąrašo sudarymas ir priežiūra

## Vienu sakiniu

Aprašykite kiekvieną parduodamą prekinį vienetą pagal jo pakuotes, eilutė po
eilutės, kad GPAIS galėtų žurnalo vienetus paversti tonomis.

## Kas ir kada

Tas, kas žino pakuotes: pirkimai, kokybė ar produkto komanda, kartu su žurnalą
pildančiu žmogumi. Naujas vienetas turi atsirasti sąraše **per 5 darbo dienas**
nuo tiekimo ar išvežimo (vienkartinei užstatinei pakuotei – 5 darbo dienos
*iki* tiekimo).

## Ko reikia

- Prekių sąrašo su kodais, **tiksliai tokiais kaip jūsų apskaitoje**.
- Kiekvienos prekės pakuočių: kas tai, iš kokios medžiagos ir kiek sveria.
  Jei tiekėjas nežino – pasverkite ir užrašykite, kaip gavote skaičių.
- Kiek prekių telpa kiekvienoje pakuotėje.

## Žingsniai

1. Sukurkite prekinį vienetą su kodu, pavadinimu ir data, nuo kurios jis
   tiekiamas. GPAIS nepriims žurnalo įrašų, ankstesnių už šią datą.
2. Pridėkite po vieną **pakuotės eilutę** kiekvienai pakuotės rūšiai.
   Kiekvienai eilutei nurodykite:
    - kategoriją: pirminė, antrinė ar tretinė;
    - rūšį (medžiagą ir naudojimą) iš GPAIS sąrašo;
    - **kiek vienetų telpa vienoje pakuotėje**;
    - **vienos pakuotės svorį** tonomis, šeši skaitmenys po kablelio;
    - ar perdirbama, jei pakuotė vienkartinė.
3. Pasikeitus pakuotei, užbaikite senąją eilutę ir pridėkite naują nuo
   pakeitimo datos. Neperrašykite seno svorio: praeitis lieka tokia, kokia buvo.
4. Nustoję pardavinėti vienetą, nurodykite pabaigos datą tik tada, kai tikrai
   žinote, kad tiekimas baigėsi.
5. Po kiekvieno pakeitimo eksportuokite sąrašą į Excel ir išsaugokite failą.

## Pavyzdys

*UAB Pavyzdys* (išgalvota įmonė) parduoda arbatos rinkinį, kodas `TEA-SET-01`.

| Pakuotės eilutė | Kategorija | Medžiaga | Vienetų pakuotėje | Vienos pakuotės svoris, t |
|---|---|---|---|---|
| Kartoninė dėžutė | pirminė | popierius | 1 | 0,000042 |
| Plėvelė | pirminė | plastikas | 1 | 0,000004 |
| Transportinė dėžė | antrinė | popierius | 12 | 0,000310 |

Transportinėje dėžėje telpa 12 rinkinių, todėl kiekvienam tenka dvyliktoji
jos dalis: 0,000310 ÷ 12 = 0,0000258 t. Vienam rinkiniui tenka
42 g + 4 g + 25,83 g = **71,83 g** pakuočių.

Atkreipkite dėmesį į plėvelę: ji sveria 3,5 g, bet GPAIS priima šešis
skaitmenis po kablelio tonomis, taigi mažiausias žingsnis – 1 g. Įmonė
pasvėrė dešimt plėvelių (35 g) ir įrašė 4 g, pažymėdama apvalinimą.

Kiekvieną skaičių perskaičiuoja `tests/test_worked_examples.py`. Išbandykite
savo duomenis [tonų skaičiuoklėje](../tools/tonnes-calculator.md).

Šiam žingsniui skirtas darbalapis: [Excel šablonai](../tools/templates.md).

## Dažnos klaidos

- **Vienetų skaičius pakuotėje suprastas atvirkščiai.** Tai, kiek vienetų
  telpa vienoje pakuotėje. Dėžė su 12 vienetų – `12`, ne `1/12`.
- **Kilogramai tonų laukelyje.** 42 g yra 0,000042 t.
- **Redaguojamas eilutės su istorija svoris.** Ankstesni ketvirčiai pateikti
  su senu svoriu. Užbaikite eilutę ir pradėkite naują.
- **Rūšies kodas skaitomas be datos.** Kodų sąrašo formatas pasikeitė
  2022 m. sausio 1 d.

## Ką saugoti kaip įrodymus

- Tiekėjų specifikacijas arba savo svėrimo įrašą (svarstyklės, data, kiek
  pavyzdžių), kiekvienai eilutei.
- Po kiekvieno pakeitimo eksportuotą prekinių vienetų sąrašą.

## Šaltiniai

- GPAIS,
  [gamintojų ir importuotojų vadovas (EN)](https://gpais.eu/documents/20143/2609924905/GII+producers+and+importers-EN_2025+02_final.pdf/9e1a2e82-d0ca-0bb7-6f34-1d9c7b52aded),
  2.1.2–2.1.4 ir 3.2 skyriai.
