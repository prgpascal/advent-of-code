import os

from utils.io import write_output


def read_input():
    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as file:
        return [line.strip() for line in file]


def solve(input):
    valid_instructions = []
    for barcode in input:
        found = False
        n = len(barcode)
        for i in range(1, n + 1):
            # subsequence of size i
            sequence = ["?"] * i
            for j, char in enumerate(barcode):
                if sequence[j % i] == "?":
                    sequence[j % i] = char
                if sequence[j % i] == char or char == "?":
                    if j == n - 1:
                        found = True
                else:
                    break  # violation

            if found:
                valid_instructions.append(sequence)
                break

    return sum(len(x) for x in valid_instructions)


def solve_1(input):
    return solve(input)


def solve_2(input):
    new_input = "".join(input)
    return solve([new_input])


input = read_input()
write_output(solve_1(input), solve_2(input))
