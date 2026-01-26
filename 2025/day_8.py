from typing import Any

from networkx import Graph

from aoc import AdventOfCode
from pprint import pprint
import networkx as nx


class Day8(AdventOfCode):
    """Advent of Code 2025 Day 8
    
    https://adventofcode.com/2025/day/8"""

    def __init__(self, file):
        super().__init__(file)

    def part_one(self):
        links_to_make = int(self.input[0])
        g, sorted_distances = self.generate_graph()

        d = 0
        while d < links_to_make and d < len(sorted_distances):
            if g.has_edge(sorted_distances[d]['i'], sorted_distances[d]['j']):
                continue
            g.add_edge(sorted_distances[d]['i'], sorted_distances[d]['j'], distance=sorted_distances[d]['distance'])
            d += 1

        circuits = nx.connected_components(g)
        sorted_circuits = sorted(circuits, key=lambda c: len(c), reverse=True)
        print(len(sorted_circuits[0])*len(sorted_circuits[1])*len(sorted_circuits[2]))

    def part_two(self):
        g, sorted_distances = self.generate_graph()
        for d in sorted_distances:
            g.add_edge(d['i'], d['j'])
            if nx.is_connected(g):
                xi = int(d['i'].split(',')[0])
                xj = int(d['j'].split(',')[0])
                print(xi*xj)
                return

    def generate_graph(self) -> tuple[Graph, list[Any]]:
        boxes = list()
        for x in range(1, len(self.input)):
            box = self.input[x].split(',')
            box[0] = int(box[0])
            box[1] = int(box[1])
            box[2] = int(box[2])
            boxes.append(box)

        g = nx.Graph()
        distances = list()
        for i in range(len(boxes)):
            g.add_node(','.join(map(str, boxes[i])))
            for j in range(i + 1, len(boxes)):
                if i != j:
                    distances.append({
                        'distance': (boxes[i][0] - boxes[j][0]) ** 2 + (boxes[i][1] - boxes[j][1]) ** 2 + (
                                boxes[i][2] - boxes[j][2]) ** 2,
                        'i': ','.join(map(str, boxes[i])),
                        'j': ','.join(map(str, boxes[j]))
                    })

        sorted_distances = sorted(distances, key=lambda d: d['distance'])
        return g, sorted_distances
