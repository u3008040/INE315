"""INE 315 Week 09 Session B tutorial - STUDENT STARTER.
40 minutes: written 5, Question 2 code 12, Question 3 code 17, review 6.
Only the two target function bodies require student edits.
All imports, data, helpers and checks are already supplied.
Run this file, or add --task FUNCTION_NAME to check one target.
A blank starter reports TODO; the completed reference passes every task.
"""

import math
import sys

# PROVIDED DATA AND HELPERS - DO NOT EDIT

STOPS = [(0, 0), (0, 1), (0, 2), (0, 8), (1, 5),
         (4, 1), (4, 3), (4, 7), (9, 4), (9, 8)]
GREEDY = [0, 1, 2, 4, 3, 7, 6, 5, 8, 9]
LOCAL = [0, 1, 2, 4, 3, 9, 8, 7, 6, 5]
FIRST_SWAP = [0, 1, 2, 4, 3, 7, 6, 9, 8, 5]
TOUR44 = [0, 1, 2, 4, 3, 7, 8, 9, 6, 5]
TOUR38 = [0, 1, 2, 4, 3, 7, 9, 8, 6, 5]
TOUR40 = [0, 2, 1, 4, 3, 7, 9, 8, 6, 5]

def cost(tour):
    total = 0
    for a, b in zip(tour, tour[1:] + tour[:1]):
        xa, ya = STOPS[a]
        xb, yb = STOPS[b]
        total += abs(xa - xb) + abs(ya - yb)
    return total

def swap(tour, i, j):
    new = tour.copy()
    new[i], new[j] = new[j], new[i]
    return new

def valid_tour(tour):
    return (len(tour) == len(STOPS) and tour[0] == 0
            and sorted(tour) == list(range(len(STOPS))))

# Prepared proposal decisions: all temperatures are 10.
# 50 -> 42 is improving; 42 -> 46 uses draw .30 and is accepted;
# 46 -> 50 uses draw .90 and is rejected.
RECORDED_STEPS = [(LOCAL.copy(), True),
                  (FIRST_SWAP.copy(), True),
                  (GREEDY.copy(), False)]

def assert_equal(actual, expected):
    """Provided checker: compare containers and tolerate tiny float errors."""
    if isinstance(expected, bool):
        assert type(actual) is bool and actual == expected, (actual, expected)
    elif isinstance(expected, (int, float)):
        assert not isinstance(actual, bool), (actual, expected)
        assert isinstance(actual, (int, float)), (actual, expected)
        assert math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-9), (
            actual, expected)
    elif isinstance(expected, dict):
        assert isinstance(actual, dict), (actual, expected)
        assert set(actual) == set(expected), (actual, expected)
        for key in expected:
            assert_equal(actual[key], expected[key])
    elif isinstance(expected, (list, tuple)):
        assert type(actual) is type(expected), (actual, expected)
        assert len(actual) == len(expected), (actual, expected)
        for left, right in zip(actual, expected):
            assert_equal(left, right)
    else:
        assert actual == expected, (actual, expected)

def assert_close(actual, expected):
    """Provided numerical checker."""
    assert math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-9), (
        actual, expected)

# QUESTION 2 - FILL ONLY THIS BODY
def accept_move(current_cost, candidate_cost, temperature, draw):
    """
    Return a bool for the stated annealing rule. Require temperature > 0 and 0 <= draw < 1;
    otherwise raise ValueError. Costs are finite nonnegative numbers in kilometres.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete accept_move")

# QUESTION 3 - FILL ONLY THIS BODY
def replay_search(start, steps):
    """
    Return {"current": tour, "best": tour, "best_history": list_of_costs} after the recorded
    steps. Include the starting best cost in history and one entry per step, including
    rejections. All input tours are valid. Return fresh tour lists and leave inputs
    unchanged.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete replay_search")

# PROVIDED PUBLIC CHECKS - DO NOT EDIT

def test_accept_move():
    assert_equal(accept_move(46, 42, 1, 0.99), True)
    assert_equal(accept_move(42, 42, 1, 0.99), True)
    assert_equal(accept_move(42, 46, 10, 0.30), True)
    assert_equal(accept_move(42, 46, 10, 0.90), False)
    assert_equal(accept_move(42, 46, 10, math.exp(-0.4)), False)
    for temperature, draw in [(0, 0.5), (1, 1.0), (1, -0.1)]:
        try:
            accept_move(42, 46, temperature, draw)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid inputs must raise ValueError")

def test_replay_search():
    result = replay_search(GREEDY, RECORDED_STEPS)
    assert_equal(result, {"current": FIRST_SWAP, "best": LOCAL,
                          "best_history": [50, 42, 42, 42]})
    assert_equal(replay_search(LOCAL, []),
                 {"current": LOCAL, "best": LOCAL, "best_history": [42]})
    rejected = replay_search(GREEDY, [(LOCAL, False)])
    assert_equal(rejected["best_history"], [50, 50])
    start = GREEDY.copy()
    candidate = LOCAL.copy()
    saved_start, saved_candidate = start.copy(), candidate.copy()
    copied = replay_search(start, [(candidate, True)])
    assert_equal((start, candidate), (saved_start, saved_candidate))
    candidate[1], candidate[2] = candidate[2], candidate[1]
    assert_equal(copied["best"], LOCAL)
    copied["current"][1], copied["current"][2] = copied["current"][2], copied["current"][1]
    assert_equal(copied["best"], LOCAL)

def run_tests():
    """Provided runner. Use --task FUNCTION_NAME to check one target."""
    tests = {
        "accept_move": test_accept_move,
        "replay_search": test_replay_search,
    }
    args = sys.argv[1:]
    if args in (["--help"], ["-h"]):
        print("Run all tasks: python " + __file__)
        print("Run one task: add --task FUNCTION_NAME")
        print("Available functions: " + ", ".join(tests))
        return 0
    if args:
        if len(args) != 2 or args[0] != "--task" or args[1] not in tests:
            print("Use --task followed by one of: " + ", ".join(tests))
            return 2
        tests = {args[1]: tests[args[1]]}
    failed = 0
    for name, check in tests.items():
        try:
            check()
        except NotImplementedError:
            print("TODO " + name + ": fill in this function body.")
            failed += 1
        except Exception as error:
            print("FAIL " + name + ": " + type(error).__name__)
            print("     " + str(error))
            failed += 1
        else:
            print("PASS " + name)
    print(str(len(tests) - failed) + "/" + str(len(tests)) + " tasks passed.")
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(run_tests())
