import os
import re
from collections import Counter, deque, namedtuple, defaultdict
from dataclasses import dataclass
from functools import reduce
from utils.analysis import clock
from utils.data_structures import Point
from utils.io import create_matrix, write_output, print_matrix, read_matrix
from math import prod

from itertools import combinations


def cell_in_matrix(cell, matrix) -> bool:
    return (
        cell[0] >= 0
        and cell[0] < len(matrix)
        and cell[1] >= 0
        and cell[1] < len(matrix[0])
    )


def read_input():
    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as file:
        return read_matrix(file)


def solve_1(matrix):
    squares = []
    for i, _ in enumerate(matrix):
        trees_in_row = []
        for j, _ in enumerate(matrix[i]):
            if matrix[i][j] == "#":
                trees_in_row.append((i, j))

        comb = list(combinations(trees_in_row, 2))

        for first, second in comb:
            distance = second[1] - first[1]
            attended_1 = (first[0] + distance, first[1])
            attended_2 = (second[0] + distance, second[1])
            if (
                cell_in_matrix(attended_1, matrix)
                and cell_in_matrix(attended_2, matrix)
                and matrix[attended_1[0]][attended_1[1]] == "#"
                and matrix[attended_2[0]][attended_2[1]] == "#"
            ):
                squares.append((first, second, attended_1, attended_2))
                
    return len(squares)


def solve_2(input):
    return "??"


input = read_input()
write_output(solve_1(input), solve_2(input))
