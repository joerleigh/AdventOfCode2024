from aoc import AdventOfCode
        
class Day12(AdventOfCode):
    """Advent of Code 2025 Day 12
    
    https://adventofcode.com/2025/day/12"""
    
    def __init__(self, file):
        super().__init__(file)
        self.presents = None

    def parse_input(self):
        parsing_present_shape = False
        self.presents = []
        self.areas = []
        present = []
        for line in self.input:
            if 'x' in line:
                size, needed_presents = line.split(': ')
                width, height = size.split('x')
                needed_presents = [int(x) for x in needed_presents.split()]
                self.areas.append((int(width), int(height), needed_presents))
            else:
                if parsing_present_shape:
                    if line.strip() == "":
                        parsing_present_shape = False
                        self.presents.append(present)
                    else:
                        present.append(line.strip())
                else:
                    if ":" in line:
                        parsing_present_shape = True
                        present = []
    
    def part_one(self):
        self.parse_input()
        total = 0
        for area in self.areas:
            naive_needed_area = sum(area[2])
            naive_present_area = (area[0]//3) * (area[1]//3)
            print(f"Needed: {naive_needed_area}, Present: {naive_present_area}, Diff: {naive_needed_area - naive_present_area}")
            if naive_needed_area - naive_present_area <= 0:
                total += 1
        print(total)
        
    def part_two(self):
        pass
    