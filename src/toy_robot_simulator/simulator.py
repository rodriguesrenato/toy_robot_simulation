from enum import Enum


class SimulatorCommands(Enum):
    """Available commands for the robot simulator."""

    PLACE = "PLACE"
    MOVE = "MOVE"
    LEFT = "LEFT"
    RIGHT = "RIGHT"
    REPORT = "REPORT"


class Simulator:
    """A generic robot capable of moving in 2D space."""

    def __init__(self):
        pass

    def execute_command(self, command: str) -> list[str]:
        """Parse a command string"""
        command_items: list[str] = command.split()

        command_action: str = command_items[0]

        match command_action:
            case SimulatorCommands.PLACE.value:
                # PLACE command should have 3 additional items: "PLACE" and "X,Y,DIRECTION"
                if len(command_items) != 2:
                    raise ValueError(f"Invalid PLACE command format: {command}")
                # Further parsing of the second item can be done here (e.g., splitting by comma)
                if len(command_items[1].split(",")) != 3:
                    raise ValueError(f"Invalid PLACE command format: {command}")
                robot_pose_str: str = command_items[1]
                print(f"PLACE command received. Place robot at {robot_pose_str}")
            case SimulatorCommands.MOVE.value:
                print("MOVE command received")
            case SimulatorCommands.LEFT.value:
                print("LEFT command received")
            case SimulatorCommands.RIGHT.value:
                print("RIGHT command received")
            case SimulatorCommands.REPORT.value:
                print("REPORT command received")
            case _:
                raise ValueError(f"Unknown command: {command}")
