#!/usr/bin/python3
""" Example of script to be included in the thesis with codefile. """
import math
from collections import Counter


def entropy(data):
    """ Compute the Shannon entropy of a sequence of bytes. """
    if len(data) == 0:
        return 0.
    counts = Counter(data).values()
    return -sum(c / len(data) * math.log2(c / len(data)) for c in counts)


if __name__ == '__main__':
    print(entropy(b"some data"))
