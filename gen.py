import random
from math import ceil, floor

class Interval: 
    def __init__(self, start: int, stop: int) -> None:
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
    
    def width(self):
        return self.stop - self.start

    def is_final(self):
        return not isinstance(self.pivot, int)

    def left_child(self):
        assert not self.is_final()
        return Interval(self.start, self.pivot)

    def right_child(self):
        assert not self.is_final()
        return Interval(self.pivot, self.stop)
    
    def lr(self):
        return self.left_child(), self.right_child()

    def rl(self):
        return self.right_child(), self.left_child()

    def generate2(self):
        return self.lr() if random.randint(0, 1) else self.rl()
    
    def generate4(self):
        first, second = self.generate2()
        four = list(first.generate2() + second.generate2())
        random.shuffle(four)
        return four
    
    def __repr__(self):
        return repr(dict(start=self.start, stop=self.stop, pivot=self.pivot))




def recur(interval: Interval):
    four_intervals = interval.generate4()
    for _interval in four_intervals:
        if _interval.is_final():
            print(_interval)
        else:
            recur(_interval)


interval = Interval(1, 1_000_000)


recur(interval)
