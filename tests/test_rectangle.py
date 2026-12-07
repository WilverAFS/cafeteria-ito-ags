from models.rectangle import Rectangle


def test_rectangles_intersect() -> None:
    first = Rectangle(0, 0, 5, 5)
    second = Rectangle(4, 4, 5, 5)
    assert first.intersects(second)


def test_touching_edges_are_not_overlap() -> None:
    first = Rectangle(0, 0, 5, 5)
    second = Rectangle(5, 0, 5, 5)
    assert not first.intersects(second)
