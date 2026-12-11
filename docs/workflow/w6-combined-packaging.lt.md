---
step: W6
status: draft
last_checked: 2026-12-11
facts: [combined-definition, combined-composition, combined-codes, combined-tax-line, ppwr-composite, product-list-fields]
---

# W6 Kombinuotos pakuotės

## Vienu sakiniu

Pakuotė, kurios skirtingų medžiagų sluoksnių negalima atskirti rankomis,
apskaitoma kaip **kombinuota**: su savo rūšies kodu ir sudėtimi procentais,
kurių suma – 100.

## Kombinuota ar sudėtinė? Kriterijus

| Klausimas | Taip | Ne |
|---|---|---|
| Ar pakuotė pagaminta iš dviejų ar daugiau skirtingų medžiagų? | Toliau | Vienos medžiagos pakuotė: įprasta eilutė |
| Ar medžiagas galima atskirti **rankomis ar paprastomis fizinėmis priemonėmis**? | **Sudėtinė**, pvz., popierinė dėžutė su išplėšiamu plastiko langeliu | **Kombinuota**, pvz., gėrimų kartoninė pakuotė, kavos pakelis iš sulydyto plastiko ir aliuminio folijos |

Sudėtinė pakuotė kaip kombinuota neapskaitoma: jos dalys yra atskiros
medžiagos, todėl aprašykite jas kaip atskiras prekinio vieneto pakuočių
eilutes.

## Ko GPAIS reikia kombinuotai eilutei

1. **Kombinuotos pakuotės rūšies kodo.** Nuo 2022 m. sausio 1 d. galiojančiame
   rūšių sąraše (CL130) kombinuotos pakuotės turi savo kodus, pavyzdžiui,
   019 pirminė, 029 antrinė (tretinė), 009 tuščia, ir atskirus kodus
   daugkartinėms bei savoms reikmėms sunaudotoms pakuotėms. Senesni (iki 2022 m.)
   kodai jas skirstė į popierines ir kitas.
2. **Sudėties procentais** pagal medžiagas: stiklas, plastikas, PET, popierius ar
   kartonas, juodieji metalai, aliuminis, mediena ar kita. Procentų suma turi
   būti **100**. Juos imkite iš GPAIS kombinuotų pakuočių pavyzdinio sąrašo arba
   iš pakuotės gamintojo.
3. **Kombinuotos pakuotės klasifikatoriaus įrašo** GPAIS, kai bendras sąrašas
   netinka arba ta pati kombinuota pakuotė naudojama daugeliui produktų. Sukurkite
   jį vieną kartą ir priskirkite visiems ją naudojantiems prekiniams vienetams.
   Jau naudojamo įrašo ištrinti negalima.
4. Visa kita – kaip bet kuriai eilutei ([W2](w2-product-list.md)): vienetų
   skaičius pakuotėje, visos vienos pakuotės svoris, kategorija, vienkartinė ar
   daugkartinė.

Masinio įkėlimo XML ([D4](../data-prep/d4-bulk-upload.md)) kiekviena medžiaga
yra elementas `kombinuota` su `medziaga` (klasifikatorius CL161) ir
`procentas` (du skaitmenys po kablelio).

## Pavyzdys

*UAB Pavyzdys* taip pat parduoda maltą kavą 12 g pakelyje iš sulydyto
plastiko, aliuminio folijos ir popieriaus. Tiekėjo deklaracijoje: 70 %
plastiko, 20 % aliuminio ir 10 % popieriaus. Viena pirminė kombinuota eilutė:
0,000012 t, 1 vienetas pakuotėje, sudėtis 70 / 20 / 10.

10 000 pakelių:

| | Tonos |
|---|---|
| Kombinuota pakuotė, visa | 10 000 × 0,000012 = **0,12** |
| iš jos plastikas (70 %) | 0,084 |
| iš jos aliuminis (20 %) | 0,024 |
| iš jos popierius (10 %) | 0,012 |

Visas svoris deklaruojamas kaip kombinuota pakuotė; išskaidymas rodo, iš ko ji
pagaminta pagal sudėtį. Perskaičiuoja `tests/test_worked_examples.py`.

## Mokestis

Mokesčio už aplinkos teršimą įstatymas kombinuotą pakuotę apibrėžia kaip
daugiasluoksnę pakuotę iš kelių medžiagų ir pakuočių atliekų mokesčio tarifuose
jai skiria **atskirą eilutę**. Prieš skaičiuodami mokestį, pasitikrinkite
galiojantį tarifą įstatyme.

!!! info "ES reglamente kriterijus kiek kitoks"
    Reglamentas (ES) 2025/40 tokią pakuotę vadina *sudėtine (composite)*:
    vienetas iš dviejų ar daugiau medžiagų, kurių negalima atskirti rankomis.
    Medžiaga, kuri yra nereikšminga vieneto dalis ir bet kuriuo atveju sudaro
    **ne daugiau kaip 5 %** jo masės, pakuotės sudėtine nedaro. Šis faktas
    vadove pažymėtas kaip tikrintinas, kol bus perskaitytas Oficialiajame
    leidinyje; GPAIS šiandien naudoja aukščiau aprašytą Lietuvos klasifikaciją.

## Dažnos klaidos

- **Procentų suma ne 100.** GPAIS jų nepriima.
- **Kombinuota pakuotė įvesta kaip popierinė**, nes popieriaus dalis didžiausia.
  Ji turi savo rūšies kodą.
- **Dėžutė su išimamu langeliu įvesta kaip kombinuota.** Ji atskiriama rankomis.
- **Sudėtis spėjama.** Paprašykite pakuotės tiekėjo deklaracijos ir ją
  išsaugokite.

## Ką saugoti kaip įrodymus

- Tiekėjo sudėties deklaraciją su data.
- Atskiriamumo patikrą: kaip nusprendėte, kombinuota ar sudėtinė.

## Šaltiniai

- Pakuočių ir pakuočių atliekų tvarkymo taisyklės (įsakymas Nr. 348), sąvokos ir
  24.2–24.3 punktai:
  [e-seimas](https://e-seimas.lrs.lt/rs/legalact/TAD/TAIS.179369/format/ISO_PDF/).
- GPAIS,
  [gamintojų ir importuotojų vadovas (EN)](https://gpais.eu/documents/20143/2609924905/GII+producers+and+importers-EN_2025+02_final.pdf/9e1a2e82-d0ca-0bb7-6f34-1d9c7b52aded),
  3.2.2 skyrius.
- Žaliasis taškas, [Pakuočių rūšys](https://www.zaliasistaskas.lt/pakuociu-rusys/)
  (kombinuota ir sudėtinė).
- Mokesčio už aplinkos teršimą įstatymas, 2 straipsnis ir tarifų priedas:
  [FAOLEX suvestinė redakcija](https://faolex.fao.org/docs/pdf/lit181600.pdf).
- GPAIS XML schemos `gpais-klasifikatoriai.xsd` (CL130, CL161) ir
  `gpais-vvs-produktai.xsd` (`KombinuotaPakuote`).
- Reglamentas (ES) 2025/40, 3 straipsnio 1 dalies 24 punktas:
  [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2025/40/oj/lit).
