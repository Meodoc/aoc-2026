#!/usr/bin/env python3

from functools import reduce

with open("../inputs/1.in", "r") as fh:
    ids = [int(id_) for id_ in fh.read().splitlines()]

common = {}

for id_ in ids:
    if id_ not in common:
        common[id_] = 1
    else:
        common[id_] += 1

t3 = sorted(common.items(), key=lambda x: x[1], reverse=True)[:3]

result = reduce(lambda a,x: a*x, [t[0] for t in t3])

with open("../answers/1a.ans", "w") as fh:
    fh.write(str(result))

