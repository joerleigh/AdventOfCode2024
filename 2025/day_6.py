from aoc import AdventOfCode, Map, Vector
from functools import reduce


class Day6(AdventOfCode):
    """Advent of Code 2025 Day 6
    
    https://adventofcode.com/2025/day/6"""

    def __init__(self, file):
        super().__init__(file)

    def part_one(self):
        all_args = []
        operators = []
        for line in self.input:
            args = line.split()
            if args[0] == '+' or args[0] == '*':
                operators = args
            else:
                all_args.append(args)
        total = 0
        for i in range(len(operators)):
            if operators[i] == '*':
                total += reduce(lambda carry, x: int(carry) * int(x[i]), all_args, 1)
            else:
                total += reduce(lambda carry, x: int(carry) + int(x[i]), all_args, 0)
        print(total)

    def part_two(self):
        map = Map(self.input)
        # print(map)
        total = 0
        col_start = 0
        op_row = map.rows() - 1
        still_looking = True
        while still_looking:
            col_end = None
            for i in range(col_start + 1, map.cols()):
                if map.value(Vector(op_row, i)) != '.':
                    col_end = i - 1
                    break
            if col_end is None:
                still_looking = False
                col_end = map.cols()
            operator = map.value(Vector(op_row, col_start))
            subtotal = 0
            if operator == '*':
                subtotal = 1
            for i in range(col_start, col_end):
                number = ""
                for j in range(map.rows() - 1):
                    if map.value(Vector(j, i)) != '.':
                        number += map.value(Vector(j, i))
                print(number)
                if operator == '+':
                    subtotal += int(number)
                else:
                    subtotal *= int(number)
            total += subtotal
            col_start = col_end + 1
            print(total)