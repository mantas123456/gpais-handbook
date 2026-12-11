---
status: draft
last_checked: 2026-12-11
---

# Tonų skaičiuoklė

Įveskite prekinio vieneto pakuočių eilutes ir vienetų skaičių. Skaičiuoklė
apskaičiuoja pakuočių tonas pagal medžiagą taip, kaip apibrėžia GPAIS laukai:
**vienetai × vienos pakuotės svoris ÷ vienetų skaičius pakuotėje**.

Viskas veikia jūsų naršyklėje. Niekas niekur nesiunčiama.

<div id="calc" class="calc" markdown="0">
  <label>Vienetai <input id="pieces" type="number" step="any" value="1200"></label>
  <table>
    <caption class="sr-only">Pakuočių eilutės</caption>
    <thead><tr><th scope="col">Eilutė</th><th scope="col">Medžiaga</th><th scope="col">Vienos pakuotės svoris, g</th><th scope="col">Vienetų pakuotėje</th><th scope="col"><span class="sr-only">Pašalinti</span></th></tr></thead>
    <tbody id="lines"></tbody>
  </table>
  <p><button type="button" id="add">Pridėti eilutę</button></p>
  <div id="out" role="status" aria-live="polite"></div>
</div>

Svoriai įvedami gramais, o rodomi tonomis su šešiais skaitmenimis po kablelio,
nes GPAIS vienos pakuotės svorį priima šešių skaitmenų po kablelio tonomis
tikslumu (1 g). Įkeltas pavyzdys – arbatos rinkinys iš
[W2](../workflow/w2-product-list.md).
