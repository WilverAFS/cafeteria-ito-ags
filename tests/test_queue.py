from geometry.queue_generator import generate_path_shapes, place_shape, validate_queue
from geometry.layout import CafeteriaLayout
from models.aisle import AisleSegment
from models.obstacle import Obstacle
from models.queue import QueueLayout
from models.rectangle import Rectangle


def simple_layout() -> CafeteriaLayout:
    return CafeteriaLayout(
        Rectangle(0, 0, 90, 100),
        (),
        (),
        (AisleSegment("principal", Rectangle(0, 20, 90, 20)),),
    )


def valid_queue() -> QueueLayout:
    return QueueLayout(
        (
            Rectangle(30, 60, 10, 10),
            Rectangle(30, 50, 10, 10),
            Rectangle(30, 40, 10, 10),
            Rectangle(20, 40, 10, 10),
        )
    )


def test_generated_shapes_are_paths_not_square_cycles() -> None:
    shapes = generate_path_shapes()
    assert shapes
    for shape in shapes:
        queue = place_shape(shape, 0, 0)
        assert queue.is_path()
        assert sorted(queue.neighbor_counts()) == [1, 1, 2, 2]


def test_square_queue_is_rejected() -> None:
    queue = QueueLayout((
        Rectangle(0, 0, 10, 10), Rectangle(10, 0, 10, 10),
        Rectangle(0, 10, 10, 10), Rectangle(10, 10, 10, 10),
    ))
    assert not queue.is_path()


def test_valid_queue_reaches_service_window_and_main_aisle_without_invading_it() -> None:
    layout = simple_layout()
    service_window = Rectangle(30, 70, 20, 10)
    assert validate_queue(valid_queue(), layout, service_window) == []


def test_queue_not_reaching_service_window_reports_violation() -> None:
    layout = simple_layout()
    service_window = Rectangle(70, 80, 10, 10)
    queue = QueueLayout(tuple(Rectangle(x, 40, 10, 10) for x in (0, 10, 20, 30)))
    violations = validate_queue(queue, layout, service_window)
    assert any("mostrador" in item for item in violations)


def test_queue_collision_is_rejected() -> None:
    layout = CafeteriaLayout(
        Rectangle(0, 0, 90, 100),
        (Obstacle("pilar", "pillar", Rectangle(20, 40, 3, 3)),),
        (),
        (AisleSegment("principal", Rectangle(0, 20, 90, 20)),),
    )
    service_window = Rectangle(30, 70, 20, 10)
    assert any("región" in item for item in validate_queue(valid_queue(), layout, service_window))


def test_queue_invading_service_window_is_rejected() -> None:
    layout = simple_layout()
    service_window = Rectangle(30, 70, 20, 10)
    queue = QueueLayout(tuple(Rectangle(30, y, 10, 10) for y in (40, 50, 60, 70)))
    assert validate_queue(queue, layout, service_window) == ["La fila invade la ventana del mostrador"]


def test_queue_invading_main_aisle_is_rejected() -> None:
    layout = simple_layout()
    service_window = Rectangle(30, 60, 20, 10)
    queue = QueueLayout(tuple(Rectangle(30, y, 10, 10) for y in (20, 30, 40, 50)))
    assert any("región" in item for item in validate_queue(queue, layout, service_window))
