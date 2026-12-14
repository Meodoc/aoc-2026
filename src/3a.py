#!/usr/bin/env python3

with open("../inputs/3.in", "r") as fh:
    forest = fh.read().splitlines()

TREE = "#"

count = 0
height = len(forest)
for r, row in enumerate(forest):
    c_trees = [c for c, ch in enumerate(row) if ch == TREE]
    for i, c_t1 in enumerate(c_trees):
        for c_t2 in c_trees[i+1:]:
            dist = c_t2 - c_t1
            if r + dist >= height:
                break
            below = forest[r + dist]
            if below[c_t1] == TREE and below[c_t2] == TREE:
                count += 1
            
with open("../answers/3a.ans", "w") as fh:
    fh.write(str(count))

