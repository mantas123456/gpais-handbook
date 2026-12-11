"""Calculations behind the handbook's worked examples. Decimal throughout, no network.

GPAIS records packaging per product unit as lines; each line gives the weight of one
package (tonnes, 6 decimal places) and how many sales items one package holds. The
packaging a journal quantity carries is therefore, per line:

    pieces * weight_of_one_package_t / items_per_package

and the handbook rounds only when it shows a result, never in between.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal

__all__ = [
    "PackagingLine",
    "add_days",
    "quarter_end",
    "tonnes_by_material",
    "tonnes_for",
    "tonnes_by_share",
]

WEIGHT_STEP_T = Decimal("0.000001")  # GPAIS: 6 decimal places of a tonne, i.e. 1 g


@dataclass(frozen=True)
class PackagingLine:
    name: str
    material: str
    weight_t: Decimal  # one package
    items_per_package: int = 1

    def __post_init__(self) -> None:
        if self.items_per_package < 1:
            raise ValueError("a package holds at least one sales item")
        if self.weight_t < 0:
            raise ValueError("weight cannot be negative")
        if self.weight_t != self.weight_t.quantize(WEIGHT_STEP_T):
            raise ValueError(f"{self.name}: GPAIS takes weight to 6 decimal places of a tonne")

    def per_item_t(self) -> Decimal:
        return self.weight_t / self.items_per_package


def tonnes_for(pieces: Decimal | int, lines: list[PackagingLine]) -> Decimal:
    """Packaging tonnes carried by `pieces` sales items with these lines."""
    return sum((Decimal(pieces) * line.per_item_t() for line in lines), Decimal(0))


def tonnes_by_material(pieces: Decimal | int, lines: list[PackagingLine]) -> dict[str, Decimal]:
    out: dict[str, Decimal] = defaultdict(Decimal)
    for line in lines:
        out[line.material] += Decimal(pieces) * line.per_item_t()
    return dict(out)


def quarter_end(year: int, quarter: int) -> date:
    if quarter not in (1, 2, 3, 4):
        raise ValueError("quarter is 1 to 4")
    first_of_next = date(year + (quarter == 4), quarter * 3 % 12 + 1, 1)
    return first_of_next - timedelta(days=1)


def add_days(day: date, days: int) -> date:
    """A calendar-day deadline: `days` days after `day` (rules count from the period's end)."""
    return day + timedelta(days=days)


def tonnes_by_share(
    pieces: Decimal | int, line: PackagingLine, shares_percent: dict[str, Decimal]
) -> dict[str, Decimal]:
    """A combined packaging line's tonnes split by its composition, which must total 100 %."""
    if sum(shares_percent.values(), Decimal(0)) != 100:
        raise ValueError("the composition of combined packaging must total 100 %")
    total = tonnes_for(pieces, [line])
    return {material: total * share / 100 for material, share in shares_percent.items()}
