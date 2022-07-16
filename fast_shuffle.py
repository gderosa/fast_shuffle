import sys
import random

class Cell:
    def __init__(self, _min, _max):
        self.min = _min
        self.max = _max
        self.pivot = random.randint(_min, _max)

    def __repr__(self):
        return repr(dict(min=self.min, max=self.max, pivot=self.pivot))

    def left(self):
        if self.min < self.pivot:
            return Cell(self.min, self.pivot - 1)
        else:
            return None

    def right(self):
        if self.pivot < self.max:
            return Cell(self.pivot + 1, self.max)
        else:
            return None

    def lr(self):
        return self.left(), self.right()

    def rl(self):
        return self.right(), self.left()

    def next2(self):
        return self.lr() if random.randint(0, 1) else self.rl()


# counter = 0


def loop(cell):
    # line_cleaner = ' ' * 16
    # global counter
    # counter += 1
    # if not counter % 100_000:
    #     print('{:,}'.format(counter), cell, line_cleaner, end="\r")
    print(cell.pivot, end=' ')
    for _next_cell in cell.next2():
        if _next_cell:
            loop(_next_cell)


cell = Cell(1, int(sys.argv[1]))

loop(cell)

