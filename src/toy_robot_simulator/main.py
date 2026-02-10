import argparse
from pathlib import Path

from toy_robot_simulator.simulator import Simulator


def existing_file(path_str: str) -> Path:
    """Argparse type function to check if a given path is valid to a existing file."""
    path = Path(path_str)
    if not path.exists():
        raise argparse.ArgumentTypeError(f"{path} does not exist")
    if not path.is_file():
        raise argparse.ArgumentTypeError(f"{path} is not a file")
    return path


def read_commands_from_filepath(filepath: Path) -> list[str]:
    """Read commands from a given file path."""
    commands = []
    with filepath.open() as file:
        for line in file:
            command = line.strip()
            if command:
                commands.append(command)
    return commands


def main() -> None:
    parser = argparse.ArgumentParser(description="Toy robot simulator")

    # Added the filepath argument to the command line interface
    parser.add_argument(
        "-f",
        "--commands-file",
        nargs="?",
        type=existing_file,
        help="Path to input file containing robot commands",
    )

    args: argparse.Namespace = parser.parse_args()

    # Read commands from the provided file path, if not provided, filepath will be None and we can handle that case
    commands_filepath = getattr(args, "commands_file", None)

    # initialise an empty list of simulator commands, to be populated if a valid filepath is provided, otherwise we can handle the case of no commands to execute
    commands: list[str] = []

    if commands_filepath is not None:
        print(f"Commands filepath: {commands_filepath}")
        commands = read_commands_from_filepath(commands_filepath)
        print(f"Commands read: {commands}")
    else:
        print("No commands filepath provided, so there is no commands to execute.")
        return

    if len(commands) == 0:
        print(
            "No commands found in the provided file, so there is no commands to execute."
        )
        return

    # Initialize the simulator and execute the commands, handling any errors that may occur during command execution
    simulator = Simulator()
    for command in commands:
        try:
            simulator.execute_command(command)
        except ValueError as e:
            print(f"Error executing command '{command}': {e}")
            continue


if __name__ == "__main__":
    main()
