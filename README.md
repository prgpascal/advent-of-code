# advent-of-code
![Python version](https://img.shields.io/badge/python-3.15-blue)

My solutions to the challenges of the [Advent of Code](https://adventofcode.com) 🎅🎄💻
- [2026](https://adventofcode.com/2026)
- [2023](https://adventofcode.com/2023)
- [2022](https://adventofcode.com/2022)
- [2021](https://adventofcode.com/2021)
- [2020](https://adventofcode.com/2020)

![progress](./progress.png)

## How to

### Install the project
Requires [uv](https://docs.astral.sh/uv/). From the repository root:

```sh
uv sync
```

Run all the commands below from the repository root.

### Create a solution
Type `uv run scripts/create.py <year> <day>` to generate `year_<year>/day_<NN>/` with a starter `solution.py` (copied from `utils/template.py`) and empty `input.txt` and `output.txt` files. Existing files are never overwritten.

Example: `uv run scripts/create.py 2021 10`

Params:
| name | type | mandatory | description |
|---|---|---|---|
| year | number | yes | The year |
| day | number (1-25) | yes | The day |

### Run the solution(s)
Type `uv run scripts/run.py [year] [day] [--w]` to run one or more solutions. Each solution prints its two answers and writes them to the `output.txt` file in its folder. The run stops at the first solution that fails.

Examples:
- `uv run scripts/run.py 2021 15`: day 15 of 2021
- `uv run scripts/run.py 2021`: every day of 2021
- `uv run scripts/run.py --day 1`: day 1 of every year
- `uv run scripts/run.py 2021 15 --w`: day 15 of 2021, in watch mode

Params:
| name | type | mandatory | default | description |
|---|---|---|---|---|
| year | number | no | all years | The year. Can also be passed as `--year` |
| day | number (1-25) | no | all days | The day. Can also be passed as `--day` |
| --w | flag | no | off | Watch mode: the selected solution(s) run again every time a `.py` or `input.txt` file in the repository is saved |

### Analyze your solution efficiency
`utils/analysis.py` provides a `clock()` decorator that prints how long the decorated function took to run. It accepts the following optional parameters:

| name | type | default | description |
|---|---|---|---|
| print_input | bool | `False` | When `True`, the function's arguments are printed too |
| print_output | bool | `False` | When `True`, the function's return value is printed too |

Example:
```python
from utils.analysis import clock

@clock(print_output=True)
def read_input():
    pass
```
