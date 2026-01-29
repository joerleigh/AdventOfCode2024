from pprint import pprint
import z3
from aoc import AdventOfCode
        
class Day10(AdventOfCode):
    """Advent of Code 2025 Day 10
    
    https://adventofcode.com/2025/day/10"""
    machines=[]
    def __init__(self, file):
        super().__init__(file)
    
    def part_one(self):
        self.parse_input()
        
        total=0
        for machine in self.machines:
            cost = self.bfs_buttons(machine)
            print(f"Machine {machine} cost {cost}")
            total += cost
        print(total)
        

    def bfs_buttons(self, machine):
        # a breadth-first search of the possible button-press combinations,
        #  until the machines lights reach the target
        initial_state = [False] * len(machine.target_lights)
        checked_states = set()
        queue = [(0, initial_state.copy(), button) for button in machine.buttons]
        while queue:
            (cost, state, button) = queue.pop(0)

            # toggle the lights
            for light in button:
                state[light] = not state[light]

            # check if we've reached the target
            if state == machine.target_lights:
                return cost+1

            # We don't need to check the same state twice
            if tuple(state) in checked_states:
                continue
            checked_states.add(tuple(state))

            # push more buttons onto the queue
            for next_button in machine.buttons:
                if next_button != button:
                    queue.append((cost + 1, state.copy(), next_button))

    def part_two(self):
        self.parse_input()

        total = 0
        for machine in self.machines:
            cost = self.z3_joltage(machine)
            print(f"Machine {machine} cost {cost}")
            total += cost
        print(total)
        
    def z3_joltage(self, machine):
        """Solve the joltage problem using Z3 solver"""
        opt = z3.Optimize()
        # Define the variables
        button_vars = [z3.Int(f'button_{i}') for i in range(len(machine.buttons))]
        for i in range(len(machine.buttons)):
            opt.add(button_vars[i] >= 0)
        
        # Define the objective function
        opt.minimize(z3.Sum(button_vars))
        
        # Define the constraints
        for j in range(len(machine.joltage)):
            applicable_buttons = [button_vars[i] for i in range(len(machine.buttons)) if j in machine.buttons[i]]
            opt.add(z3.Sum(applicable_buttons) == machine.joltage[j])
            
        result = opt.check()
        if result == z3.sat:
            total = 0
            for i in range(len(button_vars)):
                total += opt.model().eval(button_vars[i]).as_long()
            return total

    def parse_input(self):
        for line in self.input:
            pieces = line.split()
            lights_string = pieces[0]
            lights_string = lights_string[1:-1]
            lights = [c=='#' for c in lights_string]
            
            buttons_strings = pieces[1:-1]
            buttons = []
            for button_string in buttons_strings:
                button_string = button_string[1:-1]
                button = [int(c) for c in button_string.split(',')]
                buttons.append(button)
            
            joltage_string = pieces[len(pieces)-1]
            joltage_string = joltage_string[1:-1]
            joltage = [int(c) for c in joltage_string.split(',')]
            self.machines.append(self.Machine(lights, buttons, joltage))
            
    class Machine:
        target_lights=[]
        buttons=[]
        joltage=[]
        
        def __init__(self, lights, buttons, joltage):
            self.target_lights = lights
            self.buttons = buttons
            self.joltage = joltage
            
        def __str__(self):
            return f'Machine(lights={self.target_lights}, buttons={self.buttons}, joltage={self.joltage})'

        def __repr__(self) -> str:
            return self.__str__()