from toy_robot_simulator.position import Position


class TabletopMap:
    """Represents the tabletop map for the robot simulation.
    The position units are intergers and the origin (0, 0) is at the southwest corner."""

    width: int
    height: int

    def __init__(self, width: int = 5, height: int = 5):
        self.width = width
        self.height = height

    def is_valid_position(self, pos: Position) -> bool:
        """Check if the given position is within the map boundaries."""
        return 0 <= pos.x < self.width and 0 <= pos.y < self.height
