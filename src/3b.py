#!/usr/bin/env python3

with open("../inputs/3.in", "r") as fh:
    forest = fh.read()

def rot_90(p1, p2, ccw=False):
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    return (p1[0] + dy, p1[1] - dx) if ccw else \
           (p1[0] - dy, p1[1] + dx)

def check_square(t1, t2, trees):
    t3, t4 = rot_90(t1, t2), rot_90(t2, t1, ccw=True)
    return t3 in trees and t4 in trees


trees = [(x,y) for y, r in enumerate(forest.splitlines())
               for x, c in enumerate(r) if c == "#"]

hits = 0
tree_set = set(trees)
for i, tree in enumerate(trees):
    for cand in trees[i+1:]:
        if check_square(tree, cand, tree_set):
            hits += 1

with open("../answers/3b.ans", "w") as fh:
    fh.write(str(hits // 2))

