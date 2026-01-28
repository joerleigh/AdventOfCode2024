from pprint import pprint
from typing import Any

from aoc import AdventOfCode, Map, Vector


class Day9(AdventOfCode):
    """Advent of Code 2025 Day 9
    
    https://adventofcode.com/2025/day/9"""

    def __init__(self, file):
        super().__init__(file)

    def part_one(self):
        coords = map(lambda s: s.split(','), self.input)
        coords = list(map(lambda c: (int(c[0]), int(c[1])), coords))

        max_area = 0
        for i in range(len(coords)):
            for j in range(i + 1, len(coords)):
                area = self.area()
                if area > max_area:
                    max_area = area
        print(max_area)

    def area(self, coord1, coord2) -> int:
        return (abs(coord1[0] - coord2[0]) + 1) * (abs(coord1[1] - coord2[1]) + 1)

    def part_two(self):
        coords = map(lambda s: s.split(','), self.input)
        coords = list(map(lambda c: (int(c[0]), int(c[1])), coords))

        max_x = max(coords, key=lambda c: c[0])[0]
        max_y = max(coords, key=lambda c: c[1])[1]
        floor = Map.blank(max_y + 1, max_x + 1)
        print(f"Map is {max_y + 1} rows by {max_x + 1} columns. {max_x * max_y} squares total.")
        total_area = max_x * max_y

        # build up a list of vertical and horizontal edges
        print("Generating edges...")
        vertical_edges = []  # tuples: (x, y1, y2)
        horizontal_edges = []  # tuples: (y, x1, x2)
        for i in range(len(coords)):
            coord = coords[i]
            floor.set_char('#', Vector(coord[1], coord[0]))
            # check to see if we have moved horizontally or vertically
            previous = coords[(i - 1) % len(coords)]
            if coord[0] == previous[0]:
                last_y = previous[1]
                current_y = coord[1]
                if current_y > last_y:
                    vertical_edges.append((coord[0], last_y, current_y))
                    for j in range(last_y + 1, current_y):
                        floor.set_char('#', Vector(j, coord[0]))
                else:
                    vertical_edges.append((coord[0], current_y, last_y))
                    for j in range(current_y + 1, last_y):
                        floor.set_char('#', Vector(j, coord[0]))
            if coord[1] == previous[1]:
                last_x = previous[0]
                current_x = coord[0]
                if current_x > last_x:
                    horizontal_edges.append((coord[1], last_x, current_x))
                    for j in range(last_x + 1, current_x):
                        floor.set_char('#', Vector(coord[1], j))
                else:
                    horizontal_edges.append((coord[1], current_x, last_x))
                    for j in range(current_x + 1, last_x):
                        floor.set_char('#', Vector(coord[1], j))

        print("Finding largest area...")
        max_area = 0
        for i in range(len(coords)):
            corner1 = coords[i]
            for j in range(i + 1, len(coords)):
                corner2 = coords[j]

                area = self.area(corner1, corner2)
                if area > max_area:
                    # Check if the edges formed by the rectangle intersect with any of the vertical edges
                    error = False
                    top_edge = (min(corner1[1], corner2[1]), min(corner1[0], corner2[0]), max(corner1[0], corner2[0]))
                    bottom_edge = (max(corner1[1], corner2[1]), min(corner1[0], corner2[0]),
                                   max(corner1[0], corner2[0]))
                    for vertical_edge in vertical_edges:
                        if self.intersect(top_edge, vertical_edge) or self.intersect(bottom_edge, vertical_edge):
                            error = True
                            break
                    if error:
                        continue
                    left_edge = (min(corner1[0], corner2[0]), min(corner1[1], corner2[1]), max(corner1[1], corner2[1]))
                    right_edge = (max(corner1[0], corner2[0]), min(corner1[1], corner2[1]), max(corner1[1], corner2[1]))
                    # print(f"{left_edge} {right_edge}")
                    for horizontal_edge in horizontal_edges:
                        if self.intersect(left_edge, horizontal_edge) or self.intersect(right_edge, horizontal_edge):
                            error = True
                            break
                    if error:
                        continue

                    print(f"{corner1} {corner2} = {area}")
                    max_area = area
        print(max_area)

    def intersect(self, edge1: tuple[int, int, int], edge2: tuple[int, int, int]) -> bool:
        intersect = edge1[1] < edge2[0] < edge1[2] and edge2[1] <= edge1[0] <= edge2[2]
        return intersect
