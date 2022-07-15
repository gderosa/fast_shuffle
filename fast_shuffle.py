import random

class Cell:
    def __init__(self, min, max):
        self.min = min
        self.max = max
        self.pivot = random.randint(min, max)

    def __repr__(self):
        return repr(dict(min=self.min, max=self.max, pivot=self.pivot))

    def left(self):
        try:
            return Cell(self.min, self.pivot - 1)
        except ValueError:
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
    print(cell)
    for _next_cell in cell.next2():
        if _next_cell:
            loop(_next_cell)


cell = Cell(1, 10_000_000)

loop(cell)

