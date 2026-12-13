#!/usr/bin/env python3

with open("../inputs/2.in", "r") as fh:
    program = fh.read().strip()

ENC = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
REP = 6

pos = "r"
dist_tot = 0
for wp in program:
    dist_tot += (ENC[wp] - (ENC[pos] + 1)) % REP + 1
    pos = wp

with open("../answers/2a.ans", "w") as fh:
    fh.write(str(dist_tot))

