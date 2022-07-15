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


cell = Cell(1, 36)

loop(cell)

