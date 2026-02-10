from toy_robot_simulator.position import Position


def test_position_values_and_equality():
    p = Position(1, 2)
    assert p.x == 1
    assert p.y == 2
    assert Position(1, 2) == p
