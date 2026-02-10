from toy_robot_simulator.direction import Direction
from toy_robot_simulator.map import TabletopMap
from toy_robot_simulator.navigation import NavigationModule
from toy_robot_simulator.pose import Pose
from toy_robot_simulator.position import Position


def test_navigation_set_pose_on_valid_position():
    nav = NavigationModule(TabletopMap())
    pose = Pose(Position(0, 0), Direction.NORTH)
    assert nav.set_pose_on_map(pose) is True
    assert nav.current_pose == pose


def test_navigation_set_pose_on_invalid_position():
    nav = NavigationModule(TabletopMap())
    pose = Pose(Position(5, 5), Direction.NORTH)
    assert nav.set_pose_on_map(pose) is False
    assert nav.current_pose is None


def test_navigation_move_forward_not_placed():
    nav = NavigationModule(TabletopMap())
    assert nav.move_forward() is False


def test_navigation_move_forward_valid():
    nav = NavigationModule(TabletopMap())
    nav.set_pose_on_map(Pose(Position(0, 0), Direction.NORTH))
    assert nav.move_forward() is True
    assert nav.current_pose.position == Position(0, 1)


def test_navigation_move_forward_out_of_bounds():
    nav = NavigationModule(TabletopMap())
    nav.set_pose_on_map(Pose(Position(4, 4), Direction.NORTH))
    assert nav.move_forward() is False


def test_navigation_rotate_direction_clockwise():
    nav = NavigationModule(TabletopMap())
    nav.set_pose_on_map(Pose(Position(0, 0), Direction.NORTH))
    assert nav.rotate_direction(clockwise=True) is True
    assert nav.current_pose.direction == Direction.EAST


def test_navigation_rotate_direction_counter_clockwise():
    nav = NavigationModule(TabletopMap())
    nav.set_pose_on_map(Pose(Position(0, 0), Direction.NORTH))
    assert nav.rotate_direction(clockwise=False) is True
    assert nav.current_pose.direction == Direction.WEST


def test_navigation_rotate_direction_not_placed():
    nav = NavigationModule(TabletopMap())
    assert nav.rotate_direction(clockwise=True) is False
