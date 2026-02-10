from dataclasses import dataclass

from toy_robot_simulator.direction import Direction
from toy_robot_simulator.position import Position


@dataclass
class Pose:
    """Position x, y, and direction on the tabletop."""

    position: Position
    direction: Direction
