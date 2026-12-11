---
status: draft
last_checked: 2026-12-11
---

# Tonnes calculator

Enter a product unit's packaging lines and a number of pieces. The calculator
works out the packaging tonnes per material the way GPAIS's fields define it:
**pieces × weight of one package ÷ items per package**.

Everything runs in your browser. Nothing is sent anywhere.

<div id="calc" class="calc" markdown="0">
  <label>Pieces <input id="pieces" type="number" step="any" value="1200"></label>
  <table>
    <caption class="sr-only">Packaging lines</caption>
    <thead><tr><th scope="col">Line</th><th scope="col">Material</th><th scope="col">Weight of one package, g</th><th scope="col">Items per package</th><th scope="col"><span class="sr-only">Remove</span></th></tr></thead>
    <tbody id="lines"></tbody>
  </table>
  <p><button type="button" id="add">Add a line</button></p>
  <div id="out" role="status" aria-live="polite"></div>
</div>

Weights are entered in grams and shown in tonnes to six decimals, because
GPAIS takes the weight of one package to six decimals of a tonne (1 g). The
example loaded is the tea set from [W2](../workflow/w2-product-list.md).

