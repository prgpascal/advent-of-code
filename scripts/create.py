import argparse
import sys
from pathlib import Path

arg_parser = argparse.ArgumentParser()
arg_parser.add_argument("year", type=int, help="Selected year")
arg_parser.add_argument(
    "day", type=int, choices=range(1, 26), metavar="day", help="Selected day (1-25)"
)
args = arg_parser.parse_args()
year = f"year_{args.year}"
day = f"day_{args.day:02d}"


def print_file_exists_error(filename):
    print(f"ERROR: file '{filename}' already exists")


def create_file(directory, filename, content=""):
    # mode "x" also fails on a dangling symlink, so nothing is ever
    # overwritten or written outside the repository

    try:
        with open(directory / filename, "x") as file:
            file.write(content)
    except FileExistsError:
        print_file_exists_error(filename)
        return False
    return True


def generate():
    root_path = Path.cwd()
    template = (root_path / "utils" / "template.py").read_text()

    day_dir = root_path / year / day
    if not day_dir.resolve().is_relative_to(root_path.resolve()):
        sys.exit(f"ERROR: '{day_dir}' points outside '{root_path}'")
    day_dir.mkdir(parents=True, exist_ok=True)

    if create_file(day_dir, "solution.py", template):
        create_file(day_dir, "input.txt")
        create_file(day_dir, "output.txt")
        print("DONE. Good luck!")


if __name__ == "__main__":
    generate()
