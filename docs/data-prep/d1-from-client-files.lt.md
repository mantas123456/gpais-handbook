---
step: D1
status: draft
last_checked: 2026-12-11
facts: [journal-quarterly, product-list-fields]
---

# D1 Nuo kliento failų iki GPAIS žurnalo

## Vienu sakiniu

Tai, ką siunčia klientas (pardavimų išrašus, pirkimų sąrašus, kartais PDF),
paverskite žurnalo įrašais per aiškius etapus, kurių kiekvienas išsaugo visas
gautas eilutes.

## Kam skirta

Tiems, kas GPAIS įrašus ruošia kelioms įmonėms: vidinei komandai, buhalteriui
ar atitikties paslaugų teikėjui.

## Etapai

Kiekvienos įmonės failai skirtingi. GPAIS žurnalas – ne. Todėl darbą
padalykite į dvi dalis: skirtingą kiekvienai įmonei ir vienodą visoms.

```mermaid
flowchart LR
  subgraph per[Kiekvienai įmonei: konfigūruojama, ne programuojama]
    A[Gauti] --> B[Susieti stulpelius] --> C[Išvalyti] --> D[Normalizuoti] --> E[Transformuoti]
  end
  subgraph same[Vienoda visoms įmonėms]
    F[Sumuoti] --> G[Susieti pakuotes] --> H[Tikrinti] --> I[Generuoti] --> J[Ataskaita]
  end
  E --> F
```

| Etapas | Ką daro | Ko negali daryti |
|---|---|---|
| Gauti | Išsaugo kiekvieną failą tokį, kokį gavo, pagal jo maišos reikšmę | Keisti failo |
| Susieti stulpelius | Randa stulpelius: kodą, datą, kiekį, veiklą | Interpretuoti reikšmių |
| Išvalyti | Nuskaito skaičius ir datas (kablelis – lietuviškas dešimtainis skirtukas); maketo eilutes atmeta **su priežastimi** | Tyliai išmesti eilutės |
| Normalizuoti | Kliento kodus paverčia GPAIS produkto kodais; kiekius – vienetais | Spėti kodo |
| Transformuoti | Kliento judėjimus paverčia GPAIS veiklos ir gavimo būdais | Slėpti vieno kliento taisyklės kode |
| Sumuoti | Sudeda į vieną įrašą produktui, datai, gavimo ir veiklos būdui | Prarasti vieneto |
| Susieti pakuotes | Prie kiekvieno produkto prijungia pakuočių eilutes iš prekinių vienetų sąrašo | Praleisti nežinomo produkto |
| Tikrinti | Atlieka [D3](d3-checks-before-filing.md) patikras | Praleisti įspėjimo, kurio niekas neperskaitė |
| Generuoti | Parengia žurnalą (ir naujus prekinius vienetus) įkėlimui | Pakartotinai naudoti įrašo identifikatoriaus |
| Ataskaita | Žmogui skaitomas žurnalas ir svoriai patvirtinimui | |

## Taisyklės, dėl kurių rezultatą galima pagrįsti

1. **Kiekviena eilutė įeina ir išeina.** Etapo eilutės iš jo išeina arba
   patenka į atmestųjų sąrašą su priežastimi. Kiekiai sutampa kiekvienoje
   etapų riboje.
2. **Įmonės ypatumai yra konfigūracija.** Stulpelių pavadinimai, lapai, datų
   formatai, kuris judėjimas yra eksportas: viskas įmonės konfigūracijos
   faile, ne programos kode.
3. **Po sumavimo niekas nežino, kuri tai įmonė.** Jei atrodo, kad taisyklei to
   reikia, vadinasi, konfigūracijai kažko trūksta.
4. **Dešimtainė aritmetika.** Tonos su šešiais skaitmenimis po kablelio
   dvejetainiame slankiojo kablelio formate sumuojasi netiksliai. Visur
   naudokite dešimtainius tipus.

## Dažnos klaidos

- **Kopijuojama praėjusio ketvirčio skaičiuoklė.** Formulės seka eilutes, bet
  naujos eilutės formulių neseka.
- **Tuščios eilutės filtruojamos Excel'yje.** Kai kuriose „tuščiose“
  eilutėse kiekis yra sujungtame langelyje.

## Šaltiniai

- GPAIS,
  [gamintojų ir importuotojų vadovas (EN)](https://gpais.eu/documents/20143/2609924905/GII+producers+and+importers-EN_2025+02_final.pdf/9e1a2e82-d0ca-0bb7-6f34-1d9c7b52aded),
  3.2–3.3 skyriai (ko reikia žurnalui ir sąrašui).
