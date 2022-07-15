import random

class Cell:
    def __init__(self, min, max):
        self.min = min
        self.max = max
        self.pivot = random.randint(min, max)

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
    print(cell.pivot)
    for _next_cell in cell.next2():
        if _next_cell:
            loop(_next_cell)


cell = Cell(1, 200_000_000)

loop(cell)

