---
step: D5
status: draft
last_checked: 2026-12-11
facts: []
---

# D5 Audito seka kiekvienai tonai

## Vienu sakiniu

Saugokite tiek, kad bet kas galėtų deklaruotą toną atsekti iki baitų, iš
kurių ji gauta: failo, eilutės, svorio, taisyklės ir to, kas patvirtino.

## Ką čia reiškia „atsekamumas“

Ta pati idėja kaip metrologinis atsekamumas laboratorijoje: nenutrūkstama
dokumentuotų žingsnių grandinė nuo rezultato iki jo atskaitos taškų.

| Grandis | Ką saugoti |
|---|---|
| Pradinis failas | Failas toks, kokį gavote, saugomas pagal jo SHA-256 maišos reikšmę, niekada neredaguojamas. Pataisytas failas – naujas failas. |
| Pradinė eilutė | Iš kurio failo, lapo ir eilutės gautas kiekvienas įrašas |
| Pakuotės svoris | Prekinių vienetų sąrašo eksportas (pagal maišos reikšmę) ir naudota eilutė su datomis |
| Taisyklės | Darbui naudota įmonės konfigūracijos versija |
| Sprendimai | Kiekvienas susiejimo sprendimas: kas, kada, kodėl |
| Patikros | [D3](d3-checks-before-filing.md) rezultatai, kiekvieno įspėjimo pastaba |
| Patvirtinimas | Kas patvirtino, kada |
| Įkėlimas | Kas išsiųsta ir GPAIS eksportas po to, palygintas |

## Kodėl maišos reikšmė

Vėliau iš naujo apskaičiuokite saugomo failo maišos reikšmę. Jei SHA-256
sutampa, baitai yra tie patys, kuriuos naudojote. Jei ne – sužinote iškart ir
atkuriate iš atsarginės kopijos.

## Atkartojamumas

Tie patys pradiniai failai, tas pats pakuočių sąrašas ir ta pati
konfigūracija turi duoti tą patį žurnalą, baitas į baitą. Jei proceso
pakeitimas pakeistų praėjusių metų skaičius, praėjusiems metams palikite seną
versiją.

## Šaltiniai

- JCGM 200:2012, *Tarptautinis metrologijos žodynas* (VIM), metrologinio
  atsekamumo apibrėžtis (2.41) – idėjai, ne GPAIS taisyklėms:
  [BIPM](https://www.bipm.org/en/committees/jc/jcgm/publications).
