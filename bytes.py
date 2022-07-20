from dataclasses import dataclass
import random
import sys


@dataclass
class Cell:
    value: int = 0
    generation: int = 0

    def generate(self):
        order = [0, 1] if random.getrandbits(1) else [1, 0]
        values = [ (next_digit * (1<<self.generation) + self.value) for next_digit in order ]
        return [ Cell(value, self.generation + 1) for value in values ]
    

def recur(cell):
    for _cell in cell.generate():
        if _cell.generation > int(sys.argv[1]) - 1:
            yield _cell.value
        else:
            for value in recur(_cell):
                yield value


cell = Cell()

for value in recur(cell):
    print(value)
