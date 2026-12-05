"""INE 315 Week 11 Session B tutorial - STUDENT STARTER.
40 minutes: written 5, Question 2 code 12, Question 3 code 17, review 6.
Only the two target function bodies require student edits.
All imports, data, helpers and checks are already supplied.
Run this file, or add --task FUNCTION_NAME to check one target.
A blank starter reports TODO; the completed reference passes every task.
"""

import math
import sys

from statistics import median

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

def supplied_eligible(record, budget):
    return (valid_tour(record["tour"])
            and abs(cost(record["tour"]) - record["cost"]) <= 1e-9
            and record["calls"] <= budget)

def fixture(method, seed, tour, calls, seconds):
    return {"method": method, "seed": seed, "tour": tour.copy(),
            "cost": cost(tour), "calls": calls, "seconds": seconds}

# Illustrative records only; call counts and runtimes are teaching fixtures.
RECORDS = [
    fixture("Greedy", None, GREEDY, 1, 0.001),
    fixture("Local search", None, LOCAL, 18, 0.004),
    fixture("Annealing", 0, LOCAL, 20, 0.006),
    fixture("Annealing", 1, FIRST_SWAP, 16, 0.005),
    fixture("Annealing", 2, TOUR38, 22, 0.007),
    fixture("GA", 0, TOUR44, 20, 0.008),
    fixture("GA", 1, LOCAL, 20, 0.009),
    fixture("Tabu", 0, TOUR38, 20, 0.010),
    fixture("Tabu", 1, TOUR40, 20, 0.011),
]
STALE_RECORD = fixture("Tabu", 2, TOUR40, 20, 0.010)
STALE_RECORD["cost"] = 38
INVALID_RECORD = fixture("GA", 2, GREEDY, 20, 0.008)
INVALID_RECORD["tour"][-1] = INVALID_RECORD["tour"][-2]
RECORDS += [STALE_RECORD, INVALID_RECORD]

EXPECTED_SUMMARY = {'Greedy': {'runs': 1, 'best': 50, 'median': 50},
 'Local search': {'runs': 1, 'best': 42, 'median': 42},
 'Annealing': {'runs': 2, 'best': 42, 'median': 44.0},
 'GA': {'runs': 2, 'best': 42, 'median': 43.0},
 'Tabu': {'runs': 2, 'best': 38, 'median': 39.0}}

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
def check_run(record, budget):
    """
    Return one of "invalid tour", "wrong cost", "over budget" or "eligible", in that
    priority order. Raise ValueError for negative budget. Other record fields follow the
    supplied schema; calls are nonnegative integers. Do not modify the record.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete check_run")

# QUESTION 3 - FILL ONLY THIS BODY
def compare_methods(records, budget):
    """
    Return a dictionary mapping each method with eligible runs to {"runs": count, "best":
    minimum_cost, "median": median_cost}. Include only supplied_eligible(record, budget)
    records. Return {} for empty records or no eligible runs. Raise ValueError for negative
    budget. Leave records unchanged.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete compare_methods")

# PROVIDED PUBLIC CHECKS - DO NOT EDIT

def test_check_run():
    assert_equal(check_run(RECORDS[7], 20), "eligible")
    assert_equal(check_run(RECORDS[4], 20), "over budget")
    assert_equal(check_run(STALE_RECORD, 20), "wrong cost")
    assert_equal(check_run(INVALID_RECORD, 0), "invalid tour")
    zero = fixture("Test", 0, LOCAL, 0, 0.0)
    assert_equal(check_run(zero, 0), "eligible")
    try:
        check_run(zero, -1)
    except ValueError:
        pass
    else:
        raise AssertionError("Negative budget must raise ValueError")

def test_compare_methods():
    assert_equal(compare_methods(RECORDS, 20), EXPECTED_SUMMARY)
    assert_equal(compare_methods([], 20), {})
    assert_equal(compare_methods([STALE_RECORD, INVALID_RECORD], 20), {})
    assert_equal(compare_methods(list(reversed(RECORDS)), 20), EXPECTED_SUMMARY)
    assert_equal(compare_methods(RECORDS, 0), {})
    try:
        compare_methods([], -1)
    except ValueError:
        pass
    else:
        raise AssertionError("Negative budget must raise ValueError")

def run_tests():
    """Provided runner. Use --task FUNCTION_NAME to check one target."""
    tests = {
        "check_run": test_check_run,
        "compare_methods": test_compare_methods,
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
