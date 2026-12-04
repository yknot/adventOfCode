import math
from collections import Counter


test_inpt = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""


def parse(inpt):
    return [int(x) for x in inpt.split()]


def common_product(inpt, least=False):
    inpt = parse(inpt)
    counts = Counter(inpt)

    sorted_options = sorted(counts, key=counts.__getitem__, reverse=not least)

    return math.prod(sorted_options[:3])


with open("01_input") as f:
    inpt = f.read()


assert common_product(test_inpt) == 186276
assert common_product(inpt) == 485695285

assert common_product(test_inpt, least=True) == 193050
assert common_product(inpt, least=True) == 104035328
