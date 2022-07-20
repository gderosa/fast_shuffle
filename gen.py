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

    def left_child(self):
        assert not self.is_final()
        return Interval(self.start, self.pivot, self.generation + 1)

    def right_child(self):
        assert not self.is_final()
        return Interval(self.pivot, self.stop,  self.generation + 1)
    
    def lr(self):
        return self.left_child(), self.right_child()

    def rl(self):
        return self.right_child(), self.left_child()

    def generate2(self):
        return self.lr() if random.randint(0, 1) else self.rl()
    
    def __repr__(self):
        return repr(dict(start=self.start, stop=self.stop, pivot=self.pivot))



def recur(interval):
    # YIELD_IF = dict(
    #     generation=4,
    #     width=3
    # )
    #if interval.width() > YIELD_IF['width'] and interval.generation > YIELD_IF['generation']:
    #if interval.width() < 2:
    if interval.width() > 1_000 and interval.width() < 8_000:
        print(interval.start)
    elif not interval.is_final():
        # print(interval)  # DEBUG
        for child in interval.generate2():
            recur(child)
    
     
interval = Interval(0, 1_000_000)
recur(interval)