from aoc import AdventOfCode
import networkx as nx
from matplotlib import pyplot
        
class Day11(AdventOfCode):
    """Advent of Code 2025 Day 11
    
    https://adventofcode.com/2025/day/11"""
    
    cache={}
    
    def __init__(self, file):
        super().__init__(file)
    
    def part_one(self):
        dag = nx.DiGraph()
        for line in self.input:
            a, outputs = line.split(': ')
            dag.add_node(a)
            for output in outputs.split():
                dag.add_edge(a, output)
        paths = nx.all_simple_paths(dag, 'you', 'out')
        print(sum(1 for _ in paths))
        
    def part_two(self):
        dag = nx.DiGraph()
        for line in self.input:
            a, outputs = line.split(': ')
            dag.add_node(a)
            for output in outputs.split():
                dag.add_edge(a, output)

        stack = ['svr']
        self.cache = {}
        svr_fft = self.dfs(dag, 'fft', stack)
        
        stack = ['fft']
        self.cache = {}
        fft_dac = self.dfs(dag, 'dac', stack)
        
        stack = ['dac']
        self.cache = {}
        dac_out = self.dfs(dag, 'out', stack)
        
        stack = ['svr']
        self.cache = {}
        svr_dac = self.dfs(dag, 'dac', stack)
        
        stack = ['dac']
        self.cache = {}
        dac_fft = self.dfs(dag, 'fft', stack)
        
        stack = ['fft']
        self.cache = {}
        fft_out = self.dfs(dag, 'out', stack)
        
        print(svr_fft * fft_dac * dac_out + svr_dac * dac_fft * fft_out)
        
    def dfs(self, dag, target, stack):
        current = stack[-1]
        if current in self.cache:
            return self.cache[current]
        if current == target:
            return 1
        total_paths = 0
        for output in dag.successors(current):
            total_paths += self.dfs(dag, target, stack + [output])
        self.cache[current] = total_paths
        return total_paths