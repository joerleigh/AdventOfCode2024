from aoc import AdventOfCode, Map, Vector


class Day7(AdventOfCode):
    """Advent of Code 2025 Day 7
    
    https://adventofcode.com/2025/day/7"""

    splits = 0
    strengths = []

    def __init__(self, file):
        super().__init__(file)

    def part_one(self):
        manifold = Map(self.input)
        origin = manifold.find_first('S')
        manifold.set_char('|', origin + Vector.south())
        for i in range(1, manifold.rows() - 1):
            self.propagate_beams(manifold, i)
            manifold.print()
        print(self.splits)

    def part_two(self):
        manifold = Map(self.input)
        origin = manifold.find_first('S')
        manifold.set_char('|', origin + Vector.south())
        self.strengths = [0] * manifold.cols()
        self.strengths[origin.col] += 1
        for i in range(1, manifold.rows() - 1):
            self.propagate_particles(manifold, i)
            manifold.print()
            # print(self.strengths)
        print(sum(self.strengths))

    def propagate_beams(self, manifold, row):
        beams = manifold.find_all('|')
        for beam in beams:
            if beam.row != row:
                continue
            next_place = beam + Vector.south()
            next_value = manifold.value(next_place)
            if next_value == '.':
                manifold.set_char('|', next_place)
                continue
            if next_value == '^':
                manifold.set_char('|', next_place + Vector.west())
                manifold.set_char('|', next_place + Vector.east())
                self.splits += 1

    def propagate_particles(self, manifold, row):
        # todo build a list of strengths of each beam, then just count the strengths on the last row
        beams = manifold.find_all('|')
        new_strengths = [0] * manifold.cols()
        for beam in beams:
            if beam.row != row:
                continue
            next_place = beam + Vector.south()
            next_value = manifold.value(next_place)
            if next_value == '.' or next_value == '|':
                manifold.set_char('|', next_place)
                new_strengths[next_place.col] += self.strengths[next_place.col]
                continue
            if next_value == '^':
                manifold.set_char('|', next_place + Vector.west())
                new_strengths[next_place.col - 1] += self.strengths[next_place.col]
                manifold.set_char('|', next_place + Vector.east())
                new_strengths[next_place.col + 1] += self.strengths[next_place.col]
                self.splits += 1
        self.strengths = new_strengths
