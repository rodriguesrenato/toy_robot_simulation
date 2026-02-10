from enum import Enum

from toy_robot_simulator.direction import Direction
from toy_robot_simulator.pose import Pose
from toy_robot_simulator.position import Position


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

    def execute_command(self, command: str) -> bool:
        """Parse a command string and execute the corresponding action. Returns True if the command was executed successfully, False if it was invalid or could not be executed."""
        success: bool = False
        command_items: list[str] = command.split()

        command_action: str = command_items[0]

        match command_action:
            case SimulatorCommands.PLACE.value:
                # Check for PLACE command required format: "PLACE X,Y,DIRECTION"
                if len(command_items) != 2:
                    raise ValueError(
                        f"Invalid PLACE command format. Given command:{command}"
                    )

                # Check command argument format "X,Y,DIRECTION"
                robot_pose_items: list[str] = command_items[1].split(",")
                if len(robot_pose_items) != 3:
                    raise ValueError(
                        f"Invalid PLACE command argument format, must be 3 items X,Y,DIRECTION. Given command: {command}"
                    )

                # Parse command arguments
                robot_x_str: str = robot_pose_items[0]
                robot_y_str: str = robot_pose_items[1]
                robot_direction_str: str = robot_pose_items[2]

                robot_x = int(robot_x_str)
                robot_y = int(robot_y_str)
                robot_position = Position(robot_x, robot_y)

                robot_direction = Direction(robot_direction_str)

                # Create robot pose from command arguments
                robot_pose: Pose = Pose(robot_position, robot_direction)

                success = True

                print(f"PLACE command received. Place robot at {robot_pose}")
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
        return success
