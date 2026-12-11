"""The Excel templates: built, recalculated by LibreOffice, and the example's results checked.

Skipped where LibreOffice is not installed (CI installs it).
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_templates  # noqa: E402

SOFFICE = shutil.which("soffice") or shutil.which("libreoffice")


@pytest.fixture(scope="module")
def recalculated(tmp_path_factory: pytest.TempPathFactory) -> dict[str, Path]:
    if SOFFICE is None:
        pytest.skip("LibreOffice is not installed")
    built = build_templates.main()
    out = tmp_path_factory.mktemp("recalc")
    subprocess.run(
        [SOFFICE, "--headless", "--calc", "--convert-to", "xlsx", "--outdir", str(out), *map(str, built)],
        check=True,
        capture_output=True,
        timeout=180,
    )
    return {p.name: out / p.name for p in built}


def values(path: Path, sheet: str, rows: int, cols: int) -> list[tuple[object, ...]]:
    ws = load_workbook(path, data_only=True)[sheet]
    return [r[:cols] for r in ws.iter_rows(min_row=2, max_row=1 + rows, values_only=True)]


def test_product_list_worksheet(recalculated: dict[str, Path]) -> None:
    book = recalculated["gpais-product-list-worksheet.xlsx"]
    products = values(book, "Products", 2, 6)
    assert products[0][4:] == (3, 71.833)  # W2: 42 + 4 + 310/12 g per tea set
    assert products[1][4:] == (1, 12)
    lines = values(book, "Lines", 4, 12)
    assert [round(r[10], 6) for r in lines] == [0.000042, 0.000004, 0.00031, 0.000012]
    assert all(r[11] == "OK" for r in lines)
    assert {r[4] for r in values(book, "Composition", 3, 5)} == {100}


def test_journal_reconciliation(recalculated: dict[str, Path]) -> None:
    book = recalculated["gpais-journal-reconciliation.xlsx"]
    rec = values(book, "Reconcile", 2, 6)
    assert rec[0][2:] == (1200, 1200, 0, "OK")
    assert rec[1][4:] == (-40, "explained / paaiškinta")
    tonnes = {r[1]: r[2] for r in values(book, "Tonnes", 3, 3)}
    assert tonnes["Popierius ir kartonas"] == pytest.approx(0.0814)  # W3
    assert tonnes["Plastikas"] == pytest.approx(0.0048)  # W3
    assert tonnes["Kombinuota / Combined"] == pytest.approx(0.11952)  # 9 960 x 12 g
    yoy = values(book, "Year on year", 2, 5)
    assert yoy[0][4] == "OK" and yoy[1][4] == "explained / paaiškinta"


def test_a_failed_check_is_named(tmp_path: Path, recalculated: dict[str, Path]) -> None:
    """Half a gram and a composition of 90 % are refused by the Lines check."""
    from openpyxl import load_workbook as load

    src = ROOT / "docs" / "downloads" / "gpais-product-list-worksheet.xlsx"
    wb = load(src)
    wb["Lines"]["I3"] = 3.5
    wb["Composition"]["C2"] = 60
    broken = tmp_path / "broken.xlsx"
    wb.save(broken)
    out = tmp_path / "out"
    subprocess.run(
        [SOFFICE, "--headless", "--calc", "--convert-to", "xlsx", "--outdir", str(out), str(broken)],
        check=True, capture_output=True, timeout=180,
    )
    lines = values(out / "broken.xlsx", "Lines", 4, 12)
    assert lines[1][11].startswith("whole grams only")
    assert lines[3][11].startswith("composition must total 100")
