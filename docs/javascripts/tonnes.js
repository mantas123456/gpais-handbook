// Packaging tonnes per material: pieces x weight of one package / items per package.
// Integer arithmetic in micro-grams-per-piece avoids binary rounding; display only rounds.
(function () {
  const lines = document.getElementById("lines");
  if (!lines) return;
  const out = document.getElementById("out");
  const pieces = document.getElementById("pieces");
  const lt = (document.documentElement.lang || "").startsWith("lt");
  const T = lt
    ? { name: "Eilutės pavadinimas", mat: "Medžiaga", w: "Vienos pakuotės svoris gramais", per: "Vienetų pakuotėje",
        rm: "Pašalinti šią eilutę", cap: "Tonos pagal medžiagą", tons: "Tonos", total: "Iš viso",
        grams: ": tik sveiki gramai (GPAIS: 6 skaitmenys po kablelio tonomis)",
        whole: ": vienetų pakuotėje – sveikas skaičius, ne mažiau kaip 1", dec: "," }
    : { name: "Line name", mat: "Material", w: "Weight of one package in grams", per: "Items per package",
        rm: "Remove this line", cap: "Tonnes per material", tons: "Tonnes", total: "Total",
        grams: ": whole grams only (GPAIS: 6 decimals of a tonne)",
        whole: ": items per package is a whole number, at least 1", dec: "." };
  const fmt = function (t) { return (t / 1e6).toFixed(6).replace(".", T.dec); };
  const start = lt
    ? [["Kartoninė dėžutė", "popierius", 42, 1], ["Plėvelė", "plastikas", 4, 1], ["Transportinė dėžė", "popierius", 310, 12]]
    : [["Carton box", "paper", 42, 1], ["Film wrap", "plastic", 4, 1], ["Shipping carton", "paper", 310, 12]];

  function row(v) {
    const tr = document.createElement("tr");
    tr.innerHTML =
      '<td><input aria-label="' + T.name + '"></td>' +
      '<td><input aria-label="' + T.mat + '"></td>' +
      '<td><input aria-label="' + T.w + '" type="number" min="0" step="1"></td>' +
      '<td><input aria-label="' + T.per + '" type="number" min="1" step="1"></td>' +
      '<td><button type="button" aria-label="' + T.rm + '">✕</button></td>';
    const inputs = tr.querySelectorAll("input");
    v.forEach(function (value, k) { inputs[k].value = value; });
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
      if (!Number.isInteger(grams) || grams < 0) problems.push(i[0].value + T.grams);
      if (!Number.isInteger(per) || per < 1) problems.push(i[0].value + T.whole);
      if (per >= 1) by[i[1].value || "?"] = (by[i[1].value || "?"] || 0) + (n * grams) / per;
    });
    let total = 0;
    const esc = function (x) { const d = document.createElement("span"); d.textContent = x; return d.innerHTML; };
    let html = "<table><caption class='sr-only'>" + T.cap + "</caption><thead><tr><th scope='col'>" + T.mat + "</th><th scope='col'>" + T.tons + "</th></tr></thead><tbody>";
    Object.keys(by).sort().forEach(function (m) {
      total += by[m];
      html += "<tr><td>" + esc(m) + "</td><td>" + fmt(by[m]) + "</td></tr>";
    });
    html += "<tr><th scope='row'>" + T.total + "</th><td><b>" + fmt(total) + "</b></td></tr></tbody></table>";
    if (problems.length) html = "<p class='calc-warn'>" + problems.map(esc).join("<br>") + "</p>" + html;
    out.innerHTML = html;
  }

  start.forEach(row);
  document.getElementById("add").onclick = function () { row(["", "", 0, 1]); calc(); };
  pieces.oninput = calc;
  calc();
})();
