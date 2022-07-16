from cmath import sqrt
from math import ceil
import random

# Lazily shuffle a range from 0 to MAX
# For example, if MAX = 1 billion, it will use 1/1000 of the memory of directly
# invoking l = list(range(1_000_000_000))
def lazy_shuffle(MAX):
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
            assert value < MAX
            yield value



if __name__ == '__main__':
    import sys

    g = lazy_shuffle(int(float(sys.argv[1])))
    for x in g:
        print(x)

