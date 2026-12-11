"""Build the handbook's Excel templates into docs/downloads/ (not committed; CI builds them).

    python scripts/build_templates.py

Two workbooks, headers in English and Lithuanian, filled with the UAB Pavyzdys
example from W2, W3 and W6 so a reader sees the formulas working before typing:

* gpais-product-list-worksheet.xlsx   -- product units, packaging lines, combined
  composition, with checks (whole grams, items >= 1, composition = 100 %) and the
  packaging per product the way GPAIS counts it (weight / items per package);
* gpais-journal-reconciliation.xlsx   -- sales pieces against journal pieces per
  product and period, tonnes per material, and a year-on-year check.

Formulas only use functions Excel and LibreOffice share (SUMIFS, IF, ROUND,
ABS, MOD, SUMPRODUCT), so the files work in both. tests/test_templates.py
recalculates them and checks the example's results.
"""

from __future__ import annotations

from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.worksheet import Worksheet

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "downloads"
ROWS = 500  # formula and validation range per sheet
HEAD = Font(bold=True, color="FFFFFF")
HEAD_FILL = PatternFill("solid", fgColor="00796B")
INPUT_FILL = PatternFill("solid", fgColor="FFF8E1")
BAD_FILL = PatternFill("solid", fgColor="FFCDD2")
SITE = "https://mantas123456.github.io/gpais-handbook/"

CATEGORIES = ["primary / pirminė", "secondary / antrinė", "tertiary / tretinė"]
MATERIALS = [  # CL161 labels, GPAIS XML schema
    "Stiklas", "Plastikas", "PET", "Popierius ir kartonas",
    "Metalinė (juodųjų metalų)", "Metalinė (aliuminio)", "Medinė", "Kita",
    "Kitos panaudotos medžiagos",
]
YES_NO = ["yes / taip", "no / ne"]


def header(ws: Worksheet, titles: list[str], widths: list[int]) -> None:
    ws.append(titles)
    for i, w in enumerate(widths, start=1):
        cell = ws.cell(row=1, column=i)
        cell.font, cell.fill = HEAD, HEAD_FILL
        cell.alignment = Alignment(wrap_text=True, vertical="top")
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[1].height = 45
    ws.freeze_panes = "A2"


_PENDING: list[tuple[Worksheet, str]] = []


def inputs(ws: Worksheet, cols: str) -> None:
    """Mark the columns a user types into; shaded after the example rows are in,
    because a shaded empty cell counts as used and `append` would write below it."""
    _PENDING.append((ws, cols))


def shade_inputs() -> None:
    for ws, cols in _PENDING:
        for col in cols:
            for r in range(2, ROWS + 2):
                ws[f"{col}{r}"].fill = INPUT_FILL
    _PENDING.clear()


def choose(ws: Worksheet, col: str, values: list[str] | str) -> None:
    formula = values if isinstance(values, str) else '"' + ",".join(values) + '"'
    dv = DataValidation(type="list", formula1=formula, allow_blank=True)
    dv.add(f"{col}2:{col}{ROWS + 1}")
    ws.add_data_validation(dv)


def flag_bad(ws: Worksheet, rng: str, formula: str) -> None:
    ws.conditional_formatting.add(rng, FormulaRule(formula=[formula], fill=BAD_FILL))


def readme(wb: Workbook, title: str, lines: list[str]) -> None:
    ws = wb.active
    assert ws is not None
    ws.title = "Read me"
    ws["A1"] = title
    ws["A1"].font = Font(bold=True, size=14)
    for i, line in enumerate(lines, start=3):
        ws[f"A{i}"] = line
    ws[f"A{len(lines) + 4}"] = f"GPAIS Packaging Handbook: {SITE}  -  CC BY 4.0, not legal advice."
    ws.column_dimensions["A"].width = 110


# --------------------------------------------------------------------------- #
# product-unit list worksheet
# --------------------------------------------------------------------------- #


def product_list() -> Workbook:
    wb = Workbook()
    readme(wb, "GPAIS product-unit list worksheet / Prekinių vienetų sąrašo darbalapis", [
        "Prepare product units and their packaging lines before entering them in GPAIS (handbook W2, W6).",
        "Paruoškite prekinius vienetus ir pakuočių eilutes prieš įvesdami juos į GPAIS (vadovo W2, W6).",
        "",
        "Yellow cells are yours to fill in. Grey columns are calculated. Red means a check failed.",
        "Geltoni langeliai pildomi jūsų. Pilki stulpeliai skaičiuojami. Raudona - patikra nepavyko.",
        "",
        "Items per package = how many sales items ONE package holds (XML kiekisPakuoteje).",
        "Packaging per item = weight of one package / items per package. GPAIS takes weight to 6 decimals of a tonne (1 g).",
        "The example rows are UAB Pavyzdys, a made-up company. Delete them before use.",
    ])

    ws = wb.create_sheet("Products")
    header(ws, [
        "Product code / Produkto kodas", "Name / Pavadinimas",
        "Supplied from / Tiekiama nuo", "Supplied until / Tiekiama iki",
        "Lines / Eilučių", "Packaging per item, g / Pakuotės vienetui, g",
    ], [22, 34, 16, 16, 10, 22])
    inputs(ws, "ABCD")
    for code, name in (("TEA-SET-01", "Arbatos rinkinys / Tea set"), ("COFFEE-250", "Malta kava / Ground coffee")):
        ws.append([code, name, "2026-01-01", None])
    for r in range(2, ROWS + 2):
        ws[f"E{r}"] = f'=IF(A{r}="","",COUNTIF(Lines!$A:$A,A{r}))'
        ws[f"F{r}"] = f'=IF(A{r}="","",ROUND(SUMIFS(Lines!$J:$J,Lines!$A:$A,A{r}),3))'
    flag_bad(ws, f"E2:E{ROWS + 1}", 'AND($A2<>"",$E2=0)')

    ws = wb.create_sheet("Lines")
    header(ws, [
        "Product code / Produkto kodas", "Package / Pakuotė", "Category / Kategorija",
        "Material / Medžiaga", "Combined? / Kombinuota?", "Single-use? / Vienkartinė?",
        "Recyclable? / Perdirbama?", "Items per package / Vienetų pakuotėje",
        "Weight of one package, g / Vienos pakuotės svoris, g",
        "Per item, g / Vienetui, g", "Weight, t (for GPAIS) / Svoris, t (GPAIS)",
        "Check / Patikra", "Valid from / Galioja nuo", "Valid until / Galioja iki",
    ], [18, 22, 18, 22, 13, 13, 13, 14, 16, 12, 16, 30, 13, 13])
    inputs(ws, "ABCDEFGHIMN")
    choose(ws, "C", CATEGORIES)
    choose(ws, "D", "=Lists!$A$2:$A$10")
    for col in "EFG":
        choose(ws, col, YES_NO)
    rows = [
        ["TEA-SET-01", "Kartoninė dėžutė / Carton box", CATEGORIES[0], "Popierius ir kartonas", YES_NO[1], YES_NO[0], YES_NO[0], 1, 42],
        ["TEA-SET-01", "Plėvelė / Film wrap", CATEGORIES[0], "Plastikas", YES_NO[1], YES_NO[0], YES_NO[0], 1, 4],
        ["TEA-SET-01", "Transportinė dėžė / Shipping carton", CATEGORIES[1], "Popierius ir kartonas", YES_NO[1], YES_NO[0], YES_NO[0], 12, 310],
        ["COFFEE-250", "Kavos pakelis / Coffee pouch", CATEGORIES[0], "Kita", YES_NO[0], YES_NO[0], YES_NO[1], 1, 12],
    ]
    for row in rows:
        ws.append([*row, None, None, None, "2026-01-01", None])
    for r in range(2, ROWS + 2):
        ws[f"J{r}"] = f'=IF(OR(A{r}="",H{r}=""),"",I{r}/H{r})'
        ws[f"K{r}"] = f'=IF(OR(A{r}="",I{r}=""),"",ROUND(I{r}/1000000,6))'
        ws[f"L{r}"] = (
            f'=IF(A{r}="","",IF(COUNTIF(Products!$A:$A,A{r})=0,"code not in Products / kodo nėra",'
            f'IF(OR(H{r}<1,MOD(H{r},1)<>0),"items: whole number >= 1 / vienetai: sveikas >= 1",'
            f'IF(MOD(I{r},1)<>0,"whole grams only / tik sveiki gramai",'
            f'IF(AND(E{r}="{YES_NO[0]}",ABS(SUMIFS(Composition!$C:$C,Composition!$A:$A,A{r},'
            f'Composition!$B:$B,B{r})-100)>0.001),"composition must total 100 % / sudėtis turi būti 100 %",'
            f'"OK")))))'
        )
    flag_bad(ws, f"L2:L{ROWS + 1}", 'AND($L2<>"",$L2<>"OK")')

    ws = wb.create_sheet("Composition")
    header(ws, [
        "Product code / Produkto kodas", "Package (as in Lines) / Pakuotė (kaip Lines)",
        "Share, % / Dalis, %", "Material (CL161) / Medžiaga (CL161)", "Line total, % / Eilutės suma, %",
    ], [18, 30, 12, 26, 18])
    inputs(ws, "ABCD")
    choose(ws, "D", "=Lists!$A$2:$A$10")
    for mat, share in (("Plastikas", 70), ("Metalinė (aliuminio)", 20), ("Popierius ir kartonas", 10)):
        ws.append(["COFFEE-250", "Kavos pakelis / Coffee pouch", share, mat])
    for r in range(2, ROWS + 2):
        ws[f"E{r}"] = f'=IF(A{r}="","",SUMIFS($C:$C,$A:$A,A{r},$B:$B,B{r}))'
    flag_bad(ws, f"E2:E{ROWS + 1}", 'AND($E2<>"",ABS($E2-100)>0.001)')

    ws = wb.create_sheet("Lists")
    ws["A1"] = "CL161 materials (GPAIS XML schema) / CL161 medžiagos"
    ws["A1"].font = Font(bold=True)
    for i, m in enumerate(MATERIALS, start=2):
        ws[f"A{i}"] = m
    ws.column_dimensions["A"].width = 40
    wb.defined_names["Materials"] = DefinedName("Materials", attr_text="Lists!$A$2:$A$10")
    return wb


# --------------------------------------------------------------------------- #
# journal reconciliation workbook
# --------------------------------------------------------------------------- #


def reconciliation() -> Workbook:
    wb = Workbook()
    readme(wb, "GPAIS journal reconciliation / Žurnalo sutikrinimas", [
        "Prove the journal before the quarterly summary (handbook W3, W4, D3).",
        "Patikrinkite žurnalą prieš ketvirčio suvestinę (vadovo W3, W4, D3).",
        "",
        "Sales: pieces per product and period from your sales report.  Journal: the records you enter in GPAIS.",
        "Reconcile: sales against journal per product and period; every difference must be explained.",
        "Tonnes: journal pieces x packaging per item (from the product-list worksheet), per material.",
        "Year on year: each material against the same period last year, flagged beyond your threshold.",
        "The example rows are UAB Pavyzdys (handbook W3). Delete them before use.",
    ])

    ws = wb.create_sheet("Sales")
    header(ws, ["Period / Laikotarpis", "Product code / Produkto kodas", "Pieces sold / Parduota vnt.", "Source document / Šaltinis"], [14, 22, 16, 34])
    inputs(ws, "ABCD")
    ws.append(["2027Q1", "TEA-SET-01", 1200, "Pardavimai_2027Q1.xlsx"])
    ws.append(["2027Q1", "COFFEE-250", 10000, "Pardavimai_2027Q1.xlsx"])

    ws = wb.create_sheet("Journal")
    header(ws, [
        "Period / Laikotarpis", "Product code / Produkto kodas", "Date / Data",
        "Receipt (gavimo būdas) / Gavimo būdas", "Operation (veiklos būdas) / Veiklos būdas",
        "Pieces / Vnt.", "Document no. / Dokumento nr.",
    ], [14, 22, 13, 22, 30, 12, 18])
    inputs(ws, "ABCDEFG")
    ws.append(["2027Q1", "TEA-SET-01", "2027-03-31", "imported / importuota", "LT market / Lietuvos rinka", 1200, None])
    ws.append(["2027Q1", "COFFEE-250", "2027-03-31", "imported / importuota", "LT market / Lietuvos rinka", 9960, None])

    ws = wb.create_sheet("Reconcile")
    header(ws, [
        "Period / Laikotarpis", "Product code / Produkto kodas", "Sales pieces / Pardavimai vnt.",
        "Journal pieces / Žurnalas vnt.", "Difference / Skirtumas", "Status / Būsena", "Explanation / Paaiškinimas",
    ], [14, 22, 16, 16, 14, 18, 40])
    inputs(ws, "ABG")
    ws.append(["2027Q1", "TEA-SET-01"])
    ws.append(["2027Q1", "COFFEE-250", None, None, None, None, "40 pouches damaged in stock, not sold / 40 pakelių sugadinta"])
    for r in range(2, ROWS + 2):
        ws[f"C{r}"] = f'=IF(B{r}="","",SUMIFS(Sales!$C:$C,Sales!$A:$A,A{r},Sales!$B:$B,B{r}))'
        ws[f"D{r}"] = f'=IF(B{r}="","",SUMIFS(Journal!$F:$F,Journal!$A:$A,A{r},Journal!$B:$B,B{r}))'
        ws[f"E{r}"] = f'=IF(B{r}="","",D{r}-C{r})'
        ws[f"F{r}"] = f'=IF(B{r}="","",IF(E{r}=0,"OK",IF(G{r}<>"","explained / paaiškinta","CHECK / TIKRINTI")))'
    flag_bad(ws, f"F2:F{ROWS + 1}", 'LEFT($F2,5)="CHECK"')

    ws = wb.create_sheet("Per item")
    header(ws, [
        "Product code / Produkto kodas", "Material / Medžiaga",
        "Packaging per item, g / Pakuotės vienetui, g",
    ], [22, 26, 22])
    inputs(ws, "ABC")
    for code, mat, g in (
        ("TEA-SET-01", "Popierius ir kartonas", "=42+310/12"),
        ("TEA-SET-01", "Plastikas", 4),
        ("COFFEE-250", "Kombinuota / Combined", 12),
    ):
        ws.append([code, mat, g])

    ws = wb.create_sheet("Tonnes")
    header(ws, [
        "Period / Laikotarpis", "Material / Medžiaga", "Tonnes / Tonos",
    ], [14, 26, 16])
    inputs(ws, "AB")
    for mat in ("Popierius ir kartonas", "Plastikas", "Kombinuota / Combined"):
        ws.append(["2027Q1", mat])
    for r in range(2, ROWS + 2):
        # sum over Per item rows of this material: per-item g x journal pieces of that product
        ws[f"C{r}"] = (
            f'=IF(B{r}="","",ROUND(SUMPRODUCT((\'Per item\'!$B$2:$B${ROWS + 1}=B{r})*'
            f'\'Per item\'!$C$2:$C${ROWS + 1}*SUMIFS(Journal!$F:$F,Journal!$A:$A,A{r},'
            f'Journal!$B:$B,\'Per item\'!$A$2:$A${ROWS + 1}))/1000000,6))'
        )

    ws = wb.create_sheet("Year on year")
    header(ws, [
        "Material / Medžiaga", "This period, t / Šis laikotarpis, t",
        "Same period last year, t / Tas pats praėjusių metų, t", "Change / Pokytis",
        "Status / Būsena", "Explanation / Paaiškinimas",
    ], [26, 18, 22, 12, 22, 40])
    ws["H1"], ws["I1"] = "Threshold / Riba", 0.30
    ws["H1"].font = Font(bold=True)
    ws["I1"].fill = INPUT_FILL
    ws["I1"].number_format = "0%"
    inputs(ws, "ABCF")
    ws.append(["Popierius ir kartonas", "=Tonnes!C2", 0.0702])
    ws.append(["Plastikas", "=Tonnes!C3", 0.0031, None, None, "New film supplier, thicker wrap / naujas plėvelės tiekėjas"])
    for r in range(2, ROWS + 2):
        ws[f"D{r}"] = f'=IF(OR(A{r}="",C{r}="",C{r}=0),"",B{r}/C{r}-1)'
        ws[f"D{r}"].number_format = "0.0%"
        ws[f"E{r}"] = (
            f'=IF(OR(A{r}="",D{r}=""),"",IF(ABS(D{r})<=$I$1,"OK",'
            f'IF(F{r}<>"","explained / paaiškinta","CHECK / TIKRINTI")))'
        )
    flag_bad(ws, f"E2:E{ROWS + 1}", 'LEFT($E2,5)="CHECK"')
    return wb


def main() -> list[Path]:
    OUT.mkdir(parents=True, exist_ok=True)
    built = []
    for name, build in (
        ("gpais-product-list-worksheet.xlsx", product_list),
        ("gpais-journal-reconciliation.xlsx", reconciliation),
    ):
        book = build()
        shade_inputs()
        path = OUT / name
        book.save(path)
        built.append(path)
        print(f"built {path.relative_to(ROOT)}")
    return built


if __name__ == "__main__":
    main()
