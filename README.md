# toy_robot_simulation

The application is a simulation of a toy robot moving on a square tabletop, of dimensions 5 units x 5 units.

# Challenge Instructions 

There are no other obstructions on the table surface.

The robot is free to roam around the surface of the table, but must be prevented from falling to destruction. Any movement that would result in the robot falling from the table must be prevented, however further valid movement commands must still be allowed.

The application should be able to read in any one of the following commands:

```
PLACE X,Y,F
MOVE
LEFT
RIGHT
REPORT
```

- `PLACE` will put the toy robot on the table in position `X`,`Y` and facing `NORTH`, `SOUTH`, `EAST` or `WEST`.

- The origin (0,0) can be considered to be the `SOUTH` `WEST` most corner.

- The first valid command to the robot is a `PLACE` command, after that, any sequence of commands may be issued, in any order, including another `PLACE` command.

- The application should discard all commands in the sequence until a valid `PLACE` command has been executed.

- `MOVE` will move the toy robot one unit forward in the direction it is currently facing.

- `LEFT` and `RIGHT` will rotate the robot 90 degrees in the specified direction without changing the position of the robot.

- `REPORT` will announce the `X`,`Y` and `F` of the robot. This can be in any form, but standard output is sufficient.

- A robot that is not on the table should ignore the `MOVE`, `LEFT`, `RIGHT` and `REPORT` commands.

- Input can be from a file, or from standard input, as the developer chooses.

- Provide test data to exercise the application.

## Constraints

- The toy robot must not fall off the table during movement. This also includes the initial placement of the toy robot.

- Any move that would cause the robot to fall must be ignored.

# Install

Create a virtual environment to install the project

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On your local `toy_robot_simulator` folder, run the following command to install the project

```bash
pip3 install -e .[dev]
```

# Usage

The simulator can be run by `toy-robot-simulator`. In order to execute commands, you have to pass a path to a .txt file that contains a list of commands the simulator should execute. 

The filepath of the .txt commands file can be passed after the argument `-f`. It can handle an absolut path or a relative path from the current directory that it will be run. 

Example for a .txt located at `tests/dataset/input_dataset_8.txt`. Run the on the respository `toy-robot-simulation` folder:

```bash
toy-robot-simulator --commands-file ./tests/dataset/input_dataset_6.txt
```

When writing your .txt command file, the X and Y positions goes between 0 and 4, as the map is 5 x 5 units

## Output examples

When robot try to move outside the tabletop

```bash
$ toy-robot-simulator -f ./tests/dataset/input_dataset_5.txt

Commands filepath: tests/dataset/input_dataset_5.txt
Commands read: ['PLACE 0,0,SOUTH', 'MOVE', 'MOVE', 'LEFT', 'MOVE', 'MOVE', 'RIGHT', 'MOVE', 'MOVE', 'LEFT', 'LEFT', 'MOVE', 'MOVE', 'LEFT', 'REPORT']
Robot is at position X: 2, Y: 2, Facing: WEST
```

When the robot is not placed before reporting  

```bash
$ toy-robot-simulator -f ./tests/dataset/input_dataset_8.txt

Commands filepath: tests/dataset/input_dataset_8.txt
Commands read: ['MOVE', 'MOVE', 'RIGHT', 'MOVE', 'MOVE', 'RIGHT', 'MOVE', 'MOVE', 'LEFT', 'MOVE', 'REPORT']
Robot is not placed on the map.
```

# Further considerations

- A few extra print functions were added to the begining of the code in order to assist the visualization of the input commands and compare with the `REPORT` output.

- In order to keep as close as the given requirements, a simple text file with commands was chosen to be the input for the simulator, and a simple output message to visualise the result through the `REPORT` command.

- As the given requirements were specific about the tabletop size and movement/position units, the functionalities were designed taking that into account, avoiding overcomplicating the solution. 

- A set of unit and integration tests were added to mitigate the corner cases and constrains given for this challenge. It was tested with pytest-cov to visualise the total coverage and mitigate parts that need to be tested. It got a 97% in total coverage. To run the coverage test: `pytest --cov=src tests/` from the `toy_robot_simulation` directory.

- The classes were divided thinking about their responsabilities and main functionalities.