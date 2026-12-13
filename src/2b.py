#!/usr/bin/env python3

with open("../inputs/2.in", "r") as fh:
    program = list(fh.read().strip())

ENC = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
REP = 6

def calc_dist(pos, tar):
    return (ENC[tar] - (ENC[pos] + 1)) % REP + 1

pos = "r"
dist_tot = 0
while avail := set(program):
    dsts = [(wp, calc_dist(pos, wp)) for wp in avail]
    pos, dist = max(dsts, key=lambda x: x[1])
    dist_tot += dist
    program.remove(pos)

with open("../answers/2b.ans", "w") as fh:
    fh.write(str(dist_tot))

