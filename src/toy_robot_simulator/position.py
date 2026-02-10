from dataclasses import dataclass


@dataclass
class Position:
    """Represents a position in 2D space."""

    x: float
    y: float

    def __add__(self, other: "Position") -> "Position":
        """Add two positions together."""
        return Position(self.x + other.x, self.y + other.y)
