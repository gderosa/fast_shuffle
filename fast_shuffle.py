import random
import time

class Cell:
    def __init__(self, min, max):
        self.min = min
        self.max = max
        self.pivot = random.randint(min, max)

    def __repr__(self):
        return repr(dict(min=self.min, max=self.max, pivot=self.pivot))

    def is_final(self):
        return self.min == self.max

    def left(self):
        if self.min < self.max:
            return Cell(self.min, self.pivot)
        else:
            return None

    def right(self):
        try:
            return Cell(self.pivot + 1, self.max)
        except ValueError:
            return None

    def lr(self):
        return self.left(), self.right()

    def rl(self):
        return self.right(), self.left()

    def next2(self):
        return self.lr() if random.randint(0, 1) else self.rl()



def loop(cell):
    for _next_cell in cell.next2():
        if _next_cell:
            if _next_cell.is_final():
                print(_next_cell.pivot, end=' ')
            else:
                loop(_next_cell)


cell = Cell(1, 200)

loop(cell)

