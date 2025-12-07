from aoc import AdventOfCode


class Day5(AdventOfCode):
    """Advent of Code 2025 Day 5
    
    https://adventofcode.com/2025/day/5"""

    def __init__(self, file):
        super().__init__(file)
        self.ids = None
        self.ranges = None

    def part_one(self):
        self.parse()
        total = 0
        for check_id in self.ids:
            for id_range in self.ranges:
                if id_range[0] <= check_id <= id_range[1]:
                    total += 1
                    break
        print(total)

    def part_two(self):
        self.parse()
        total = 0
        for id_range in self.ranges:
            total += id_range[1] - id_range[0] + 1
        print(total)

    def parse(self):
        self.ranges = []
        self.ids = []
        getting_ranges = True
        for line in self.input:
            if line == '':
                getting_ranges = False
                continue
            if getting_ranges:
                range_values = line.split('-')
                self.ranges.append((int(range_values[0]), int(range_values[1])))
            else:
                self.ids.append(int(line))

        changed = True
        while changed:
            temp_ranges = []
            for_removal = []
            changed = False
            for a in range(len(self.ranges)):
                range_a = self.ranges[a]
                if range_a not in for_removal:
                    for b in range(a+1, len(self.ranges)):
                        range_b = self.ranges[b]
                        if range_b not in for_removal:
                            if range_a[1] >= range_b[0] and range_a[0] <= range_b[1]:
                                # They overlap
                                range_a = (min(range_a[0], range_b[0]), max(range_a[1], range_b[1]))
                                for_removal.append(range_b)
                                changed = True
                    temp_ranges.append(range_a)
            self.ranges = temp_ranges
