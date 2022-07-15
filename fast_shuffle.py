

from winreg import REG_OPTION_VOLATILE


class SampleGenerator:
    def __init__(self, min, max):
        assert(min < max)
        self.min = min
        self.max = max
        self.delta = max - min
        self.pivot = None
        self.left = None
        self.right = None
    
    def __iter__(self):
        self.pivot = self.min
        return self

    def __next__(self):
        if self.pivot == self.max:
            raise StopIteration
        retval = self.pivot
        self.pivot += 1
        return retval


if __name__ == '__main__':
    sc = SampleGenerator(12, 16)
    for x in sc:
        print(x)
    
