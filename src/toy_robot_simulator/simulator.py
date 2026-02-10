from enum import Enum

from toy_robot_simulator.direction import Direction
from toy_robot_simulator.map import TabletopMap
from toy_robot_simulator.pose import Pose
from toy_robot_simulator.position import Position
from toy_robot_simulator.robot import Robot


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
        """Initialize a robot simulator."""
        # Create a default tabletop map and robot module
        self.tabletop_map = TabletopMap()
        self.robot = Robot(self.tabletop_map)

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

                success = self.execute_place_command(robot_pose)

            case SimulatorCommands.MOVE.value:
                success = self.execute_move_command()

            case SimulatorCommands.LEFT.value:
                success = self.execute_turn_left_command()

            case SimulatorCommands.RIGHT.value:
                success = self.execute_turn_right_command()

            case SimulatorCommands.REPORT.value:
                success = self.execute_report_command()

            case _:
                raise ValueError(f"Unknown command: {command}")

        return success

    def execute_move_command(self) -> bool:
        """Execute the MOVE command. Returns True if the move was successful, False if it would go out of bounds or not placed yet."""
        print("Executing MOVE command")

        return self.robot.move_forward()

    def execute_turn_right_command(self) -> bool:
        """Execute the RIGHT command. Rotate robot 90 degrees clockwise."""
        print("Executing RIGHT command")

        return self.robot.turn_right()

    def execute_turn_left_command(self) -> bool:
        """Execute the LEFT command. Rotate robot 90 degrees counter-clockwise."""
        print("Executing LEFT command")

        return self.robot.turn_left()

    def execute_place_command(self, pose: Pose) -> bool:
        """Execute the PLACE command. Place robot at specific coordinates and direction. Returns True if the placement was successful, False if it would be out of bounds."""
        print(f"Executing PLACE command with pose: {pose}")

        return self.robot.place_on_map(pose)

    def execute_report_command(self) -> None:
        """Execute the REPORT command. Get current robot pose. Returns None if the robot is not placed on the map."""
        print("Executing REPORT command")

        robot_pose = self.robot.get_pose()
        if robot_pose is not None:
            print(
                f"Robot is at position X: {robot_pose.position.x}, Y: {robot_pose.position.y}, Facing: {robot_pose.direction.name}"
            )
        else:
            print("Robot is not placed on the map.")
