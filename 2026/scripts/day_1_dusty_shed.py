from collections import defaultdict
from math import prod
from pathlib import Path


def dusty_shed(k: int = 3) -> int:
    counts = defaultdict(int)
    top = set()

    with open(f'{Path(__file__).parent.parent}/inputs/day_1_dusty_shed.txt', 'r') as file:
        ids = file.read().splitlines()

    for id_ in ids:
        id_ = int(id_)
        counts[id_] += 1

        if id_ in top:
            continue

        if len(top) < k:
            top.add(id_)

        else:
            weakest = min(top, key=counts.__getitem__)

            if counts[id_] > counts[weakest]:
                top.remove(weakest)
                top.add(id_)

    return prod(top)

print(dusty_shed())
