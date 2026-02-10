from pathlib import Path

import pytest

from toy_robot_simulator.direction import Direction
from toy_robot_simulator.main import read_commands_from_filepath
from toy_robot_simulator.pose import Pose
from toy_robot_simulator.position import Position
from toy_robot_simulator.simulator import Simulator


def test_read_sample_dataset_file():
    filepath = Path(__file__).parents[1] / "dataset" / "input_dataset_1.txt"
    commands = read_commands_from_filepath(filepath)
    assert len(commands) > 0


def test_simulator_place_invalid_format_raises():
    sim = Simulator()
    with pytest.raises(ValueError):
        sim.execute_command("PLACE")


def test_simulator_unknown_command_raises():
    sim = Simulator()
    with pytest.raises(ValueError):
        sim.execute_command("JUMP 1")


def test_simulator_integration_sample_dataset_1():
    filepath = Path(__file__).parents[1] / "dataset" / "input_dataset_1.txt"

    commands = read_commands_from_filepath(filepath)

    sim = Simulator()
    for command in commands:
        sim.execute_command(command)

    assert sim.robot.get_pose() == Pose(
        position=Position(x=3, y=3), direction=Direction.NORTH
    )


def test_simulator_integration_sample_dataset_4():
    filepath = Path(__file__).parents[1] / "dataset" / "input_dataset_4.txt"

    commands = read_commands_from_filepath(filepath)

    sim = Simulator()
    for command in commands:
        sim.execute_command(command)

    assert sim.robot.get_pose() == Pose(
        position=Position(x=0, y=0), direction=Direction.SOUTH
    )


def test_simulator_integration_sample_dataset_5():
    filepath = Path(__file__).parents[1] / "dataset" / "input_dataset_5.txt"

    commands = read_commands_from_filepath(filepath)

    sim = Simulator()
    for command in commands:
        sim.execute_command(command)

    assert sim.robot.get_pose() == Pose(
        position=Position(x=2, y=2), direction=Direction.WEST
    )


def test_simulator_integration_re_place_robot():
    filepath = Path(__file__).parents[1] / "dataset" / "input_dataset_6.txt"

    commands = read_commands_from_filepath(filepath)

    sim = Simulator()
    for command in commands:
        sim.execute_command(command)

    assert sim.robot.get_pose() == Pose(
        position=Position(x=2, y=2), direction=Direction.SOUTH
    )


def test_simulator_integration_robot_placed_after_commands():
    filepath = Path(__file__).parents[1] / "dataset" / "input_dataset_7.txt"

    commands = read_commands_from_filepath(filepath)

    sim = Simulator()
    for command in commands:
        sim.execute_command(command)

    assert sim.robot.get_pose() == Pose(
        position=Position(x=2, y=2), direction=Direction.SOUTH
    )


def test_simulator_integration_robot_not_placed():
    filepath = Path(__file__).parents[1] / "dataset" / "input_dataset_8.txt"

    commands = read_commands_from_filepath(filepath)

    sim = Simulator()
    for command in commands:
        sim.execute_command(command)

    assert sim.robot.get_pose() is None
