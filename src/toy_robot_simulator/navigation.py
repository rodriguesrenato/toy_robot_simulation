from toy_robot_simulator.direction import Direction
from toy_robot_simulator.map import TabletopMap
from toy_robot_simulator.pose import Pose
from toy_robot_simulator.position import Position


class NavigationModule:
    """A navigation module responsible for handling robot movement and direction changes on the tabletop map."""

    def __init__(self, tabletop_map: TabletopMap):
        """
        Initialize a navigation module.
        """
        self.map: TabletopMap = tabletop_map
        self.current_pose: Pose | None = None

    def set_pose_on_map(self, pose: Pose) -> bool:
        """Place robot at specific coordinates and direction. Returns True if the placement was successful, False if it would be out of bounds."""

        if self.map.is_valid_position(pose.position):
            self.current_pose = pose
            return True
        return False

    def move_forward(self) -> bool:
        """Move robot forward by one unit in the current direction.
        Returns True if the move was successful, False if it would go out of bounds or not placed yet."""

        # Check if robot is placed on the map
        if self.current_pose is None:
            return False

        # Compute new position based on current direction
        new_position: Position = (
            self.current_pose.position
            + self.get_direction_unit_movement(self.current_pose.direction)
        )

        # Check if the new position is valid on the map before moving
        if self.map.is_valid_position(new_position):
            self.current_pose = Pose(new_position, self.current_pose.direction)
            return True
        return False

    def rotate_direction(self, clockwise: bool) -> bool:
        """Get current direction. Return True if the rotation was successful, False if the given direction is invalid."""
        if self.current_pose is None:
            return False

        # Check for clockwise or counter-clockwise rotation and compute new direction accordinglythrough a simple mapping
        # of current direction to new direction based on the rotation direction
        if clockwise:
            turn_cw_mapping = {
                Direction.NORTH: Direction.EAST,
                Direction.EAST: Direction.SOUTH,
                Direction.SOUTH: Direction.WEST,
                Direction.WEST: Direction.NORTH,
            }
            new_direction = turn_cw_mapping.get(self.current_pose.direction, None)
            if new_direction is not None:
                self.current_pose = Pose(self.current_pose.position, new_direction)
                return True
            return False
        else:
            turn_ccw_mapping = {
                Direction.NORTH: Direction.WEST,
                Direction.WEST: Direction.SOUTH,
                Direction.SOUTH: Direction.EAST,
                Direction.EAST: Direction.NORTH,
            }
            new_direction = turn_ccw_mapping.get(self.current_pose.direction, None)
            if new_direction is not None:
                self.current_pose = Pose(self.current_pose.position, new_direction)
                return True
            return False

    def get_direction_unit_movement(self, direction: Direction) -> Position:
        """Get the unit movement for the current direction."""
        if direction == Direction.NORTH:
            return Position(0, 1)
        elif direction == Direction.SOUTH:
            return Position(0, -1)
        elif direction == Direction.EAST:
            return Position(1, 0)
        elif direction == Direction.WEST:
            return Position(-1, 0)
        else:
            raise ValueError(f"Invalid direction: {direction}")
