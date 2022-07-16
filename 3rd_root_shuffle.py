from cmath import sqrt
import sys
from math import ceil
import random

def fast_shuffle(NNN):
    # for example, NNN=1B, NN=1M, N=1k
    N   = ceil(NNN**(1/3))
    NN  = N**2
    MAX = N**3
    THRESHOLD = 0

    if MAX < THRESHOLD:
        shuffle_me = list(range(NN))
        random.shuffle(shuffle_me)
        for value in shuffle_me:
            yield value
    else:
        small_chunk_ptrs = list(range(NN))
        random.shuffle(small_chunk_ptrs)
        for i in range(N):
            large_chunk = []
            for j in range(N):
                index = N * small_chunk_ptrs[(i*N) + j]
                small_chunk = list(range(index, index+N))
                large_chunk += small_chunk
            random.shuffle(large_chunk)
            for value in large_chunk:
                if value < NNN:
                    yield value






if __name__ == '__main__':
    g = fast_shuffle(int(float(sys.argv[1])))
    for x in g:
        print(x)
