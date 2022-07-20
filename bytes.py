import sys
from math import ceil, log2
import random
from dataclasses import dataclass

NBITS = 8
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

    def values_within(self, max):  # TODO: a Generator class??
        nbits_f = log2(max)
        generation = ceil(nbits_f / NBITS)
        for value in self.values_at_generation(generation):
            if value < max:
                yield value



if __name__ == '__main__':
    max = int(sys.argv[1])

    nbits_f = log2(max)
    nbytes_f = nbits_f / 8
    nhexdigits = ceil(nbytes_f) * 2

    cell = Cell()

    try:
        for value in cell.values_within(max):
            print('0x%0*x' % (nhexdigits, value), '\t', '{:,}'.format(value))
    except BrokenPipeError:
        pass

