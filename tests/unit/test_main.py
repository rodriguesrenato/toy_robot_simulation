import argparse

import pytest

from toy_robot_simulator.main import (
    existing_file,
    main,
    read_commands_from_filepath,
)


def test_read_commands_from_filepath(tmp_path):
    content = "PLACE 0,0,NORTH\nMOVE\nREPORT\n\n"
    p = tmp_path / "commands.txt"
    p.write_text(content)
    commands = read_commands_from_filepath(p)
    assert commands == ["PLACE 0,0,NORTH", "MOVE", "REPORT"]


def test_existing_file_valid(tmp_path):
    p = tmp_path / "test.txt"
    p.write_text("test")
    assert existing_file(str(p)) == p


def test_existing_file_not_exists():
    with pytest.raises(argparse.ArgumentTypeError):
        existing_file("/nonexistent/path/file.txt")


def test_existing_file_is_directory(tmp_path):
    with pytest.raises(argparse.ArgumentTypeError):
        existing_file(str(tmp_path))


def test_main_no_commands_file(monkeypatch):
    monkeypatch.setattr("sys.argv", ["prog"])
    result = main()
    assert result is None


def test_main_with_empty_file(tmp_path, monkeypatch):
    p = tmp_path / "commands.txt"
    p.write_text("")
    monkeypatch.setattr("sys.argv", ["prog", "-f", str(p)])
    result = main()
    assert result is None


def test_main_with_commands(tmp_path, monkeypatch):
    p = tmp_path / "commands.txt"
    p.write_text("PLACE 0,0,NORTH\nMOVE\nREPORT\n")
    monkeypatch.setattr("sys.argv", ["prog", "-f", str(p)])
    result = main()
    assert result is None  # main() doesn't explicitly return, so returns None


def test_main_with_invalid_command(tmp_path, monkeypatch):
    p = tmp_path / "commands.txt"
    p.write_text("PLACE 0,0,NORTH\nINVALID_COMMAND\nREPORT\n")
    monkeypatch.setattr("sys.argv", ["prog", "-f", str(p)])
    result = main()
    assert result is None  # Should continue despite the error
