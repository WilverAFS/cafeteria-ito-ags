from geometry.layout import (
    build_default_layout,
    main_aisle_is_connected,
    validate_layout,
)


def test_expected_fixed_elements_are_loaded() -> None:
    layout = build_default_layout()
    assert len(layout.obstacles) == 13
    assert sum(item.kind == "pillar" for item in layout.obstacles) == 8
    assert len(layout.doors) == 5
    assert len(layout.main_aisles) == 2


def test_all_elements_are_inside_cafeteria() -> None:
    layout = build_default_layout()
    validate_layout(layout)
    for obstacle in layout.obstacles:
        assert obstacle.area.is_inside(layout.bounds)
    for door in layout.doors:
        assert door.area.is_inside(layout.bounds)
        assert door.clearance_area.is_inside(layout.bounds)


def test_main_aisle_segments_are_connected() -> None:
    assert main_aisle_is_connected(build_default_layout())


def test_door_clearances_are_not_smaller_than_required() -> None:
    layout = build_default_layout()
    external = [door for door in layout.doors if door.external]
    internal = [door for door in layout.doors if not door.external]
    assert all(
        door.clearance_area.width >= 20 or door.clearance_area.height >= 20
        for door in external
    )
    assert all(
        door.clearance_area.width >= 15 and door.clearance_area.height >= 15
        for door in internal
    )
