"""INE 315 individual assignment · Week 15 · Python 3 standard library.
Complete check_note, cost_if_valid and choose. Add your own tests and analysis.
Run python dispatch.py in the folder where you saved the file.
"""
from itertools import product

# Each record has a note, a model-proposed quantity and its evidence.
NOTES = [
    ("Request 4 kits. Reserve 6 crates.", 4, "Request 4 kits."),
    ("Request 2 kits. Reserve 5 crates.", 5, "Reserve 5 crates."),
    ("Request 3 kits. Reserve 2 crates.", 3, "Request 3 kits."),
    ("Request 5 kits. Reserve 4 crates.", 5, "Request 5 kits."),
    ("Request 1 kit. Reserve 2 crates.", True, "Request 1 kit."),
    ("Request 6 kits. Reserve 3 crates.", 6, "Request 6 kits."),
]
CAP = [4, 5]                # North, South
COST = [[2, 6], [4, 1]]    # columns East, West
WEST = 3


def check_note(note, value, quote):
    """Return an accepted integer East request or None for manual review."""
    raise NotImplementedError("Complete check_note")


def cost_if_valid(plan, cap, demand, cost):
    """Return total cost or None. Shapes are guaranteed 2 by 2."""
    raise NotImplementedError("Complete cost_if_valid")


def candidates(cap):
    """All candidate rows in lexicographic order, including infeasible ones."""
    for a, b, c, d in product(range(cap[0]+1), range(cap[0]+1),
                              range(cap[1]+1), range(cap[1]+1)):
        yield [[a, b], [c, d]]


def choose(cap, demand, cost):
    """Return (cost, plan) for the first cheapest feasible plan or None."""
    raise NotImplementedError("Complete choose")


def run(records):
    rows = []
    for i, record in enumerate(records, 1):
        east = check_note(*record)
        result = None if east is None else choose(CAP, [east, WEST], COST)
        status = "review" if east is None else "infeasible" if result is None else "dispatch"
        rows.append((i, east, status, result))
    return rows


def smoke_tests():
    assert check_note(*NOTES[0]) == 4
    assert check_note(*NOTES[1]) is None
    assert check_note(*NOTES[4]) is None
    assert cost_if_valid([[1, 0], [0, 3]], CAP, [1, 3], COST) == 5
    assert cost_if_valid([[2, -1], [0, 4]], CAP, [2, 3], COST) is None
    assert choose(CAP, [1, 3], COST) == (5, [[1, 0], [0, 3]])
    assert choose(CAP, [7, 3], COST) is None


if __name__ == "__main__":
    try:
        smoke_tests()
        print("Public checks passed")
        for row in run(NOTES):
            print(row)
    except NotImplementedError as exc:
        print("Next step:", exc)
