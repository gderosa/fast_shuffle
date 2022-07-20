from dataclasses import dataclass
import random

BASE = 2

@dataclass
class Cell:
    value: int = 0
    generation: int = 0

    def generate(self):
        order = list(range(BASE))
        random.shuffle(order)
        # print(order)
        values = [ (next_digit * BASE**self.generation + self.value) for next_digit in order ]
        # print(values)
        return [ Cell(value, self.generation + 1) for value in values ]
    

def recur(cell):
    for _cell in cell.generate():
        if _cell.generation > 2:
            print(_cell.value)
        else:
            # print(_cell)
            recur(_cell)


cell = Cell()

recur(cell)
