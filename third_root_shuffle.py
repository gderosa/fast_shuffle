from math import ceil
import random


def _expand_range_args(*args):
    start = 0
    step = 1
    if len(args) == 1:
        stop = args[0]
    if len(args) == 2:
        start, stop = args
    if len(args) == 3:
        start, stop, step = args
    # extra
    range_size = ceil((stop - start) / step)
    return start, stop, step, range_size


# Lazily scramble* a range from 0 to MAX
# For example, if MAX = 1 billion, it will use 1/1000 of the memory
# compared to directly invoking
#   l = list(range(1_000_000_000))
#   random.shuffle(l)
# --
# * Scramble = statistically imperfect (but faster and less resource hungry) shuffle
#
def _scrambled_range_generator_single(MAX):
    # For example, if MAX = 999_999_997, then NN = 1_000_000 and N = 1_000
    N   = ceil(MAX**(1/3))
    NN  = N**2

    small_chunk_ptrs = list(range(NN))
    random.shuffle(small_chunk_ptrs)
    for i in range(N):
        large_chunk = []
        for j in range(N):
            index = N * small_chunk_ptrs[(i*N) + j]
            small_chunk = list(range(index, min(index+N, MAX)))
            large_chunk += small_chunk
        random.shuffle(large_chunk)
        for value in large_chunk:
            assert value < MAX  # replce with an "if" if you don't "trust" the above min(index+N, MAX) to keep things "within limit"
            yield value


# Lazily scramble the range that would be created with range(*args)
def scrambled_range_generator(*args):
    start, stop, step, range_size = _expand_range_args(*args)
    for value in _scrambled_range_generator_single(range_size):
        yield start + value * step



# DEMO:

# Invoke from the commandline with 1, 2 or 3 args (like the range() function in Python...)

if __name__ == '__main__':
    import sys

    args = list(map(lambda s: int(float(s)), sys.argv[1:]))
    start, stop, step, range_size = _expand_range_args(*args)

    # Example 1
    print('---')
    g = scrambled_range_generator(start, stop, step)
    for value in g:
        print(value)

    print('---')
    g = scrambled_range_generator(start, stop, step)
    it = iter(g)
    for value in it:
        print(value)

    print('---')
    g = scrambled_range_generator(start, stop, step)
    it = iter(g)
    for _ in range(range_size):
        print(next(it))

