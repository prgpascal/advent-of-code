import os
from collections import Counter

from utils.io import write_output


def read_input():
    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as file:
        return Counter(int(line.strip()) for line in file)


def solve_1(input):
    a, b, c, *_ = (x[0] for x in input.most_common())
    return a * b * c


def solve_2(input):
    a, b, c, *_ = reversed([x[0] for x in input.most_common()])
    return a * b * c


input = read_input()
write_output(solve_1(input), solve_2(input))
