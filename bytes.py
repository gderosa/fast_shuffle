import sys
from math import ceil
import random
from dataclasses import dataclass

NBITS = 1
BASE = 1 << NBITS

@dataclass
class Cell:
    value: int = 0
    generation: int = 0

    def generate(self):
        order = list(range(BASE))
        random.shuffle(order)
        values = [ (next_digit << (NBITS * self.generation)) + self.value for next_digit in order ]
        # values = [ next_digit + self.value * BASE for next_digit in order ]
        return [ Cell(value, self.generation + 1) for value in values ]



def generator(cell=Cell(), max_generations=0):
    if cell.generation == max_generations:
        yield cell.value
    else:
        for child_cell in cell.generate():
            for value in generator(child_cell, max_generations):
                yield value



if __name__ == '__main__':
    ngenerations = int(sys.argv[1])
    nhexdigits = 2 * ceil(ngenerations * NBITS / 8)
    cell = Cell()

    for value in generator(cell, ngenerations):
        print('0x%0*x' % (nhexdigits, value), '\t', '{:,}'.format(value))

