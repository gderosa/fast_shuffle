

from winreg import REG_OPTION_VOLATILE


class SampleCell:
    def __init__(self, min, max):
        assert(min < max)
        self.min = min
        self.max = max
        self.delta = max - min
        self.pivot = self.min
    
    def __iter__(self):
        self.pivot = self.min
        return self

    def __next__(self):
        if self.pivot > self.max:
            raise StopIteration
        retval = self.pivot
        self.pivot += 1
        return retval


if __name__ == '__main__':
    sc = SampleCell(12, 3456)
    for x in sc:
        print(x)
    
