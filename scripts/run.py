import glob
import subprocess
import sys
import time

from watchdog.events import PatternMatchingEventHandler
from watchdog.observers import Observer
import argparse

TIME_THRESHOLD = 1000
ROOT_DIR = "."

DAYS = range(1, 26)

arg_parser = argparse.ArgumentParser()
arg_parser.add_argument(
    "year", type=int, nargs="?", help="Selected year (default: all)"
)
arg_parser.add_argument(
    "day",
    type=int,
    nargs="?",
    choices=DAYS,
    metavar="day",
    help="Selected day (default: all)",
)
arg_parser.add_argument(
    "--year", dest="year_opt", type=int, metavar="YEAR", help="Selected year"
)
arg_parser.add_argument(
    "--day", dest="day_opt", type=int, choices=DAYS, metavar="DAY", help="Selected day"
)
arg_parser.add_argument("--w", action="store_true", help="Run in watch mode")
args = arg_parser.parse_args()
year = args.year if args.year is not None else args.year_opt
day = args.day if args.day is not None else args.day_opt
watch = args.w

year_glob = f"year_{year}" if year is not None else "year_*"
# 2020 folders are named "day-NN", later years "day_NN"
day_glob = f"day[-_]{day:02d}" if day is not None else "day[-_]*"
input_files = sorted(glob.glob(f"{ROOT_DIR}/{year_glob}/{day_glob}/*.py"))

current_time = lambda: round(time.time() * 1000)
run_times = [current_time()]


def run_files():
    total_files = len(input_files)
    executed_files = 0
    if len(input_files) > 0:
        for file in input_files:
            print(f"Running {file}")
            error = subprocess.run([sys.executable, file], check=False).returncode
            print()
            if error:
                break
            executed_files += 1
    else:
        print("No files found")
    print(f"Done ({executed_files}/{total_files} files)")


def on_file_change(event):
    if current_time() - run_times[-1] > TIME_THRESHOLD:
        run_times.append(current_time())
        run_files()


if __name__ == "__main__":
    print("\033[H\033[2J\033[3J", end="")
    print(args, "\n")
    run_files()
    if watch:
        # watchdog matches patterns against the full absolute path, hence "**/"
        patterns = ["**/*.py", "**/input.txt"]
        ignore_patterns = ["**/run.py"]
        ignore_directories = False
        case_sensitive = True
        my_event_handler = PatternMatchingEventHandler(
            patterns=patterns,
            ignore_patterns=ignore_patterns,
            ignore_directories=ignore_directories,
            case_sensitive=case_sensitive,
        )
        my_event_handler.on_modified = on_file_change

        my_observer = Observer()
        my_observer.schedule(my_event_handler, ROOT_DIR, recursive=True)
        my_observer.start()
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            my_observer.stop()
