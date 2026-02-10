from toy_robot_simulator.map import TabletopMap
from toy_robot_simulator.navigation import NavigationModule
from toy_robot_simulator.pose import Pose


class Robot:
    """A generic robot capable of moving in 2D space."""

    def __init__(self, tabletop_map: TabletopMap):
        """
        Initialize a robot.
        """
        self.tabletop_map: TabletopMap = map
        self.current_pose: Pose | None = None
        self.nav = NavigationModule(tabletop_map)

    def place_on_map(self, pose: Pose) -> bool:
        """Place robot at specific coordinates and direction. Returns True if the placement was successful, False if it would be out of bounds."""
        return self.nav.set_pose_on_map(pose)

    def move_forward(self) -> bool:
        """Move robot forward by one unit in the current direction.
        Returns True if the move was successful, False if it would go out of bounds or not placed yet."""
        return self.nav.move_forward()

    def turn_right(self) -> bool:
        """Rotate robot 90 degrees clockwise."""
        return self.nav.rotate_direction(clockwise=True)

    def turn_left(self) -> bool:
        """Rotate robot 90 degrees counter-clockwise."""
        return self.nav.rotate_direction(clockwise=False)

    def get_pose(self) -> Pose | None:
        """Get current robot pose. Returns None if the robot is not placed on the map."""
        return self.nav.current_pose
