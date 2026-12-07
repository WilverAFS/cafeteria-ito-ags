import pytest

from models.rectangle import Rectangle


def test_rectangles_intersect() -> None:
    assert Rectangle(0, 0, 5, 5).intersects(Rectangle(4, 4, 5, 5))


def test_touching_edges_are_not_overlap() -> None:
    first = Rectangle(0, 0, 5, 5)
    second = Rectangle(5, 0, 5, 5)
    assert not first.intersects(second)
    assert first.touches_or_intersects(second)


def test_rectangle_inside_container() -> None:
    assert Rectangle(2, 2, 3, 3).is_inside(Rectangle(0, 0, 10, 10))


def test_non_positive_dimensions_are_rejected() -> None:
    with pytest.raises(ValueError):
        Rectangle(0, 0, 0, 2)
