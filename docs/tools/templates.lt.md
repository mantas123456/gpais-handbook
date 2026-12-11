---
status: draft
last_checked: 2026-12-11
---

# Excel šablonai

Dvi nemokamos darbaknygės su antraštėmis anglų ir lietuvių kalbomis, užpildytos
*UAB Pavyzdys* pavyzdžiu, kad prieš pildydami matytumėte, kaip veikia formulės.
Atsidaro Excel ir LibreOffice. Geltoni langeliai – jūsų; pilki stulpeliai
skaičiuojami; raudonas langelis – nepavykusi patikra.

## Prekinių vienetų sąrašo darbalapis

[Atsisiųsti gpais-product-list-worksheet.xlsx](../downloads/gpais-product-list-worksheet.xlsx){ .md-button }

Paruoškite prekinius vienetus ir jų pakuočių eilutes prieš įvesdami juos į GPAIS
([W2](../workflow/w2-product-list.md), [W6](../workflow/w6-combined-packaging.md)).

| Lapas | Ką daro |
|---|---|
| Products | Viena eilutė prekiniam vienetui; suskaičiuoja eilutes ir parodo pakuočių kiekį vienetui gramais taip, kaip skaičiuoja GPAIS |
| Lines | Viena eilutė pakuotės eilutei; gramus paverčia GPAIS reikalingomis tonomis (šeši skaitmenys po kablelio) |
| Composition | Kombinuotos eilutės medžiagų dalys; suma turi būti 100 % |
| Lists | CL161 medžiagų pavadinimai iš GPAIS schemos išskleidžiamiesiems sąrašams |

**Kiekvienos eilutės patikros:** kodas yra lape Products; vienetų skaičius
pakuotėje – sveikas skaičius, ne mažesnis kaip 1; svoris – sveikais gramais;
kombinuotos eilutės sudėtis sudaro 100 %.

## Žurnalo sutikrinimo darbaknygė

[Atsisiųsti gpais-journal-reconciliation.xlsx](../downloads/gpais-journal-reconciliation.xlsx){ .md-button }

Įrodykite žurnalą prieš tvirtindami ketvirčio suvestinę
([W3](../workflow/w3-journal.md), [W4](../workflow/w4-quarterly-summary.md),
[D3](../data-prep/d3-checks-before-filing.md)).

| Lapas | Ką daro |
|---|---|
| Sales | Vienetai pagal produktą ir laikotarpį iš pardavimų ataskaitos, su šaltinio failu |
| Journal | Įrašai, kuriuos įvedate į GPAIS |
| Reconcile | Pardavimai prieš žurnalą pagal produktą ir laikotarpį: **OK**, **paaiškinta** (parašėte kodėl) arba **TIKRINTI** |
| Per item | Pakuočių kiekis vienetui pagal medžiagą, iš prekinių vienetų darbalapio |
| Tonnes | Žurnalo vienetai × pakuotės vienetui, pagal medžiagą |
| Year on year | Kiekviena medžiaga prieš tą patį praėjusių metų laikotarpį; viršijus ribą (pradžioje 30 %) reikia paaiškinimo |

Pavyzdyje 40 kavos pakelių sugadinta sandėlyje ir neparduota: skirtumas
parodytas ir paaiškintas, o ne paslėptas.

## Kaip jie sukurti

Failus kiekvieno surinkimo metu sugeneruoja `scripts/build_templates.py`. Testas
abu perskaičiuoja LibreOffice ir patikrina pavyzdžio rezultatus pagal W2 ir W3
pavyzdžius (`tests/test_templates.py`).
