import math
from collections import defaultdict
from functools import reduce

def parse_input(fname):
    with open(fname, "r") as fobj:
        junctions = sorted([tuple(int(x) for x in line.strip().split(',')) for line in fobj.readlines()])

    distances = []
    for i in range(len(junctions)):        
        x1, y1, z1 = junctions[i]
        for j in range(i+1, len(junctions)):
            x2, y2, z2 = junctions[j]
            dist = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2) 
            distances.append([dist, tuple([x1,y1,z1]), tuple([x2,y2,z2])])

    return junctions, sorted(distances)


if __name__ == "__main__":
    junctions, distances = parse_input("input.txt")

    # Map each point to the circuit it is currently in
    circuits = dict()
    for n, junction in enumerate(junctions):
        circuits[junction] = n

    for dist, p1, p2 in distances:
        # check we don't already have these in the same circuit:
        if circuits[p1] == circuits[p2]:
            continue

        # combine - make everything in p2's circuit become p1's circuit number
        old_circuit = circuits[p2]
        new_circuit = circuits[p1]
        for point, circuit in circuits.items():
            if circuit == old_circuit:
                circuits[point] =  new_circuit

        if len(set(circuits.values())) == 1:
            print(p1[0] * p2[0])
            break