"""Every number in a worked example is recomputed here. Change a page, change its test."""

from __future__ import annotations

from datetime import date
from decimal import Decimal

import pytest
import yaml

from gpaiscalc import (
    PackagingLine,
    add_days,
    quarter_end,
    tonnes_by_material,
    tonnes_by_share,
    tonnes_for,
)

D = Decimal
TEA_SET = [
    PackagingLine("carton box", "paper", D("0.000042"), 1),
    PackagingLine("film wrap", "plastic", D("0.000004"), 1),
    PackagingLine("shipping carton", "paper", D("0.000310"), 12),
]


def test_w2_per_item_weights() -> None:
    """W2: the shipping carton is shared by the 12 sets it holds."""
    assert TEA_SET[2].per_item_t() * 12 == D("0.000310")
    per_set_g = sum(line.per_item_t() for line in TEA_SET) * 1_000_000
    assert round(per_set_g, 2) == D("71.83")


def test_w3_quarter_tonnes() -> None:
    """W3: 1 200 sets placed on the Lithuanian market in Q1."""
    total = tonnes_for(1200, TEA_SET)
    assert total == D("0.0862")
    by = tonnes_by_material(1200, TEA_SET)
    assert by == {"paper": D("0.0814"), "plastic": D("0.0048")}


def test_w3_negative_correction() -> None:
    """W3: 40 sets returned and recorded as -40 pieces reduce the tonnes."""
    assert round(tonnes_for(1200 - 40, TEA_SET), 6) == D("0.083327")


def test_g2_deadlines_2027() -> None:
    """G2: calendar-day deadlines for the 2026 reports and the 2027 quarters."""
    year_end = date(2026, 12, 31)
    assert add_days(year_end, 30) == date(2027, 1, 30)
    assert add_days(year_end, 50) == date(2027, 2, 19)
    assert [add_days(quarter_end(2027, q), 30) for q in (1, 2, 3)] == [
        date(2027, 4, 30),
        date(2027, 7, 30),
        date(2027, 10, 30),
    ]
    assert add_days(quarter_end(2026, 4), 30) == date(2027, 1, 30)


def test_weights_must_have_six_decimals() -> None:
    with pytest.raises(ValueError):
        PackagingLine("label", "paper", D("0.0000035"))
    with pytest.raises(ValueError):
        PackagingLine("box", "paper", D("0.000040"), 0)


def test_facts_used_by_the_examples_match_the_facts_file() -> None:
    facts = {f["id"]: f for f in yaml.safe_load(open("data/regulations.yml", encoding="utf-8"))}
    assert facts["quarterly-summary-30-days"]["values"]["days_after_quarter"] == 30
    assert facts["annual-report-30-50-days"]["values"] == {"form_days": 30, "submit_days": 50}
    assert facts["product-list-fields"]["values"]["weight_decimals_t"] == 6


def test_w6_coffee_pouch() -> None:
    """W6: 10 000 combined coffee pouches of 12 g, 70 % plastic, 20 % aluminium, 10 % paper."""
    pouch = PackagingLine("coffee pouch", "combined", D("0.000012"), 1)
    assert tonnes_for(10_000, [pouch]) == D("0.12")
    split = tonnes_by_share(10_000, pouch, {"plastic": D(70), "aluminium": D(20), "paper": D(10)})
    assert split == {"plastic": D("0.084"), "aluminium": D("0.024"), "paper": D("0.012")}
    with pytest.raises(ValueError):
        tonnes_by_share(1, pouch, {"plastic": D(70), "aluminium": D(20)})


def test_e1_kettles() -> None:
    """E1: EEĮ weight excludes the battery; 2 500 kettles of 1.180 kg."""
    assert (D("1.250") - D("0.070")) / 1000 == D("0.00118")
    kettle = PackagingLine("kettle", "small equipment", D("0.001180"), 1)
    assert tonnes_for(2500, [kettle]) == D("2.95")


def test_o1_engine_oil() -> None:
    """O1: 5 l at 0.87 kg/l is 0.004350 t; 800 canisters carry 3.48 t."""
    per_canister_t = D(5) * D("0.87") / 1000
    assert per_canister_t == D("0.00435")
    assert tonnes_for(800, [PackagingLine("engine oil", "oil", D("0.004350"), 1)]) == D("3.48")


def test_o2_van_without_battery() -> None:
    """O2: 1 640 kg van with a 22 kg battery is 1.618 t in GPAIS."""
    assert (D(1640) - D(22)) / 1000 == D("1.618")


def test_w11_paper_target() -> None:
    """W11: 83 % of 0.0814 t paper packaging must be proven recycled."""
    assert round(D("0.0814") * D("0.83"), 4) == D("0.0676")
