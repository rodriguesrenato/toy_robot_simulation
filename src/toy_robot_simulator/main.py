import argparse
from pathlib import Path


def existing_file(path_str: str) -> Path:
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


def main():
    parser = argparse.ArgumentParser(description="Toy robot simulator")

    parser.add_argument(
        "-f",
        "--commands-file",
        nargs="?",
        type=existing_file,
        help="Path to input file containing robot commands",
    )

    args: argparse.Namespace = parser.parse_args()

    commands_filepath = getattr(args, "commands_file", None)

    if commands_filepath is not None:
        print(f"Commands filepath: {commands_filepath}")
        commands = read_commands_from_filepath(commands_filepath)
        print(f"Commands read: {commands}")
    else:
        print("No commands filepath provided.")


if __name__ == "__main__":
    main()
