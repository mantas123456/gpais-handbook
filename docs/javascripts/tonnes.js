// Packaging tonnes per material: pieces x weight of one package / items per package.
// Integer arithmetic in micro-grams-per-piece avoids binary rounding; display only rounds.
(function () {
  const lines = document.getElementById("lines");
  if (!lines) return;
  const out = document.getElementById("out");
  const pieces = document.getElementById("pieces");
  const start = [
    ["Carton box", "paper", 42, 1],
    ["Film wrap", "plastic", 4, 1],
    ["Shipping carton", "paper", 310, 12],
  ];

  function row(v) {
    const tr = document.createElement("tr");
    tr.innerHTML =
      '<td><input aria-label="Line name" value="' + v[0] + '"></td>' +
      '<td><input aria-label="Material" value="' + v[1] + '"></td>' +
      '<td><input aria-label="Weight of one package in grams" type="number" min="0" step="1" value="' + v[2] + '"></td>' +
      '<td><input aria-label="Items per package" type="number" min="1" step="1" value="' + v[3] + '"></td>' +
      '<td><button type="button" aria-label="Remove this line">✕</button></td>';
    tr.querySelector("button").onclick = function () { tr.remove(); calc(); };
    tr.querySelectorAll("input").forEach(function (i) { i.oninput = calc; });
    lines.appendChild(tr);
  }

  function calc() {
    const n = Number(pieces.value);
    const by = {};
    let problems = [];
    lines.querySelectorAll("tr").forEach(function (tr) {
      const i = tr.querySelectorAll("input");
      const grams = Number(i[2].value), per = Number(i[3].value);
      if (!Number.isInteger(grams) || grams < 0) problems.push(i[0].value + ": whole grams only (GPAIS: 6 decimals of a tonne)");
      if (!Number.isInteger(per) || per < 1) problems.push(i[0].value + ": items per package is a whole number, at least 1");
      if (per >= 1) by[i[1].value || "?"] = (by[i[1].value || "?"] || 0) + (n * grams) / per;
    });
    let total = 0;
    let html = "<table><caption class='sr-only'>Tonnes per material</caption><thead><tr><th scope='col'>Material</th><th scope='col'>Tonnes</th></tr></thead><tbody>";
    Object.keys(by).sort().forEach(function (m) {
      total += by[m];
      html += "<tr><td>" + m + "</td><td>" + (by[m] / 1e6).toFixed(6) + "</td></tr>";
    });
    html += "<tr><th scope='row'>Total</th><td><b>" + (total / 1e6).toFixed(6) + "</b></td></tr></tbody></table>";
    if (problems.length) html = "<p class='calc-warn'>" + problems.join("<br>") + "</p>" + html;
    out.innerHTML = html;
  }

  start.forEach(row);
  document.getElementById("add").onclick = function () { row(["", "", 0, 1]); calc(); };
  pieces.oninput = calc;
  calc();
})();
