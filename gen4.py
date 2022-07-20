import random
from math import ceil, floor

class Interval: 
    def __init__(self, start: int, stop: int, generation=0) -> None:
        assert start < stop
        self.start = start
        self.stop = stop
        if stop - start > 1:
            if random.getrandbits(1):
                self.pivot = ceil((start + stop) / 2)
            else:
                self.pivot = floor((start + stop) / 2)
        else:
            self.pivot = None
        self.generation = generation
    
    def width(self):
        return self.stop - self.start

    def is_final(self):
        return not isinstance(self.pivot, int)

    def left(self):
        return Interval(self.start, self.pivot)

    def right(self):
        return Interval(self.pivot, self.stop)
    

    def __repr__(self):
        return repr(dict(start=self.start, stop=self.stop, pivot=self.pivot))


class Interval2:
    def __init__(self, first: Interval, second: Interval) -> None:
        self.first = first
        self.second = second
    
    def generate(self):
        choice = random.randint([0, 1, 2, 3])
        if choice == 0:
            return Interval2(self.first.left, self.second.left), Interval2(self.first.right, self.second.right) 
        elif choice == 1:
            return Interval2(self.first.left, self.second.right), Interval2(self.first.right, self.second.left)
        elif choice == 2:
            return Interval2(self.first.right, self.second.left), Interval2(self.first.left, self.second.right)
        elif choice == 3:
            return Interval2(self.first.right, self.second.right)

