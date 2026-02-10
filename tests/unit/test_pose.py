from toy_robot_simulator.direction import Direction
from toy_robot_simulator.pose import Pose
from toy_robot_simulator.position import Position


def test_pose_holds_position_and_direction():
    pos = Position(0, 0)
    pose = Pose(pos, Direction.EAST)
    assert pose.position is pos
    assert pose.direction == Direction.EAST
