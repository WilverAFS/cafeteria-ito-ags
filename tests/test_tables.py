from geometry.collision import overlapping_table_pairs
from models.chair import Side
from models.table import Table, occupied_sides, shared_side


def test_shared_side_is_detected_for_complete_edge() -> None:
    first = Table(0, 0)
    second = Table(8, 0)
    assert shared_side(first, second) == Side.EAST
    assert shared_side(second, first) == Side.WEST


def test_partial_contact_does_not_join_tables() -> None:
    assert shared_side(Table(0, 0), Table(8, 1)) is None


def test_occupied_sides_are_reported() -> None:
    tables = [Table(0, 0), Table(8, 0), Table(0, 8)]
    assert occupied_sides(0, tables) == {Side.EAST, Side.SOUTH}


def test_overlap_is_not_considered_a_valid_union() -> None:
    tables = [Table(0, 0), Table(7, 0)]
    assert overlapping_table_pairs(tables) == [(0, 1)]
    assert shared_side(tables[0], tables[1]) is None
