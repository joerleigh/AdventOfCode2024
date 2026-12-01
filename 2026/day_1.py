from pprint import pprint

from aoc import AdventOfCode


class Day1(AdventOfCode):
    """Advent of Code 2026 Day 1
    
    https://adventofcode.com/2026/day/1"""

    def __init__(self, file):
        super().__init__(file)

    def part_one(self):
        freqs = dict()
        for line in self.input:
            id = int(line)
            if id not in freqs:
                freqs[id] = 0
            freqs[id] += 1
        sorted_freqs = sorted([{'freq': freqs[x], 'id': x} for x in freqs.keys()], key=lambda x: x['freq'],
                              reverse=True)
        pprint(sorted_freqs)
        print(sorted_freqs[0]['id'] * sorted_freqs[1]['id'] * sorted_freqs[2]['id'])

    def part_two(self):
        freqs = dict()
        for line in self.input:
            id = int(line)
            if id not in freqs:
                freqs[id] = 0
            freqs[id] += 1
        sorted_freqs = sorted([{'freq': freqs[x], 'id': x} for x in freqs.keys()], key=lambda x: x['freq'])
        pprint(sorted_freqs)
        print(sorted_freqs[0]['id'] * sorted_freqs[1]['id'] * sorted_freqs[2]['id'])
