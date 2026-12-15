import os
from collections import Counter

from utils.io import write_output

COLORS = "roygbv"
REARRANGED_COLORS = "r" + COLORS[:0:-1]
DISTANCES = {x: i for i, x in enumerate(COLORS)}


def read_input():
    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as file:
        return file.readline().strip()


def calculate_distance(curr, next_color):
    if DISTANCES[next_color] > DISTANCES[curr]:
        return DISTANCES[next_color] - DISTANCES[curr]
    else:
        return len(COLORS) - (DISTANCES[curr] - DISTANCES[next_color])


def solve(input):
    current = "r"
    result = []
    for step in input:
        dist = calculate_distance(current, step)
        result.append(dist)
        current = step
    return sum(result)


def solve_1(input):
    return solve(input)


def solve_2(input):
    counter = Counter(input)
    rearranged_input = ""
    for x in REARRANGED_COLORS:
        rearranged_input += x * counter[x]
    return solve(rearranged_input)


input = read_input()
write_output(solve_1(input), solve_2(input))
