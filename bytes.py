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
        values = [ (left_digit << (NBITS * self.generation)) + self.value for left_digit in order ]
        # values = [ BASE * self.value + right_digit for right_digit in order ]
        return [ Cell(value, self.generation + 1) for value in values ]

    def values_at_generation(self, generation=0):
        if self.generation == generation:
            yield self.value
        else:
            for child_cell in self.generate():
                for value in child_cell.values_at_generation(generation):
                    yield value





if __name__ == '__main__':
    ngenerations = int(sys.argv[1])
    nhexdigits = 2 * ceil(ngenerations * NBITS / 8)
    cell = Cell()

    for value in cell.values_at_generation(ngenerations):
        #if value < 10**10:
        print('0x%0*x' % (nhexdigits, value), '\t', '{:,}'.format(value))

