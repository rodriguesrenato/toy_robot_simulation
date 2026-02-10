from toy_robot_simulator.direction import Direction
from toy_robot_simulator.map import TabletopMap
from toy_robot_simulator.navigation import NavigationModule
from toy_robot_simulator.position import Position


def test_tabletop_map_valid_and_invalid_positions():
    m = TabletopMap(width=5, height=5)
    assert m.is_valid_position(Position(0, 0))
    assert m.is_valid_position(Position(4, 4))
    assert not m.is_valid_position(Position(5, 5))


def test_get_direction_unit_movement():
    m = TabletopMap()
    nav = NavigationModule(m)
    assert nav.get_direction_unit_movement(Direction.NORTH) == Position(0, 1)
    assert nav.get_direction_unit_movement(Direction.SOUTH) == Position(0, -1)
    assert nav.get_direction_unit_movement(Direction.EAST) == Position(1, 0)
    assert nav.get_direction_unit_movement(Direction.WEST) == Position(-1, 0)
