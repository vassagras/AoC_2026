import os
from collections import Counter
from functools import reduce
import operator
import heapq

file = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), r"inputs\day_01"), 'r')

ids = [int(_.strip()) for _ in file.read().splitlines()]
counter_ids = Counter(ids)

result_1 = reduce(operator.mul, [v for v, c in counter_ids.most_common(3)])

print("Part 1 result: {}".format(result_1))
print()

least_3 = [v for v, k in heapq.nsmallest(3, counter_ids.items(), key=lambda x: x[1])]
result_2 = reduce(operator.mul, least_3)

print("Part 2 result: {}".format(result_2))
print()
