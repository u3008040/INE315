"""INE 315 Week 06 Session B tutorial - STUDENT STARTER.
40 minutes: written 5, Question 2 code 12, Question 3 code 17, review 6.
Only the two target function bodies require student edits.
All imports, data, helpers and checks are already supplied.
Run this file, or add --task FUNCTION_NAME to check one target.
A blank starter reports TODO; the completed reference passes every task.
"""

import math
import sys

from statistics import variance

# PROVIDED DATA AND HELPERS - DO NOT EDIT

class Node:
    def __init__(self, name, window):
        self.name = name
        self.seen = [20] * window
        self.orders = []

    def place_order(self, incoming):
        forecast = sum(self.seen) / len(self.seen)
        order = incoming + (incoming - forecast)
        self.seen.append(incoming)
        self.seen.pop(0)
        self.orders.append(order)
        return order

def run_chain(demand, window):
    names = ['Retailer', 'Wholesaler', 'Distributor', 'Factory']
    nodes = [Node(name, window) for name in names]
    for request in demand:
        passed_on = request
        for node in nodes:
            passed_on = node.place_order(passed_on)
    return nodes

DEMAND = [20, 20, 22, 22, 22, 22]
RETAIL_ORDERS = [20, 20, 24, 23, 22, 22]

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
def variance_ratio(demand, orders):
    """
    Return sample variance of orders divided by sample variance of demand. Return None if
    there are fewer than two observations or demand variance is zero.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete variance_ratio")

# QUESTION 3 - FILL ONLY THIS BODY
def rank_windows(demand, windows):
    """
    Return a list of (window, factory_sample_variance) tuples sorted by increasing unrounded
    factory variance, then increasing window on an exact tie. Return [] if fewer than two
    demand observations or no windows are supplied.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete rank_windows")

# PROVIDED PUBLIC CHECKS - DO NOT EDIT

def test_variance_ratio():
    assert_equal(variance_ratio([20, 20, 22], [20, 20, 24]), 4.0)
    assert_equal(variance_ratio(DEMAND, RETAIL_ORDERS), 2.40625)
    assert_equal(variance_ratio([1, 2, 3], [2, 4, 6]), 4.0)
    assert_equal(variance_ratio([0, 2], [0, 0]), 0.0)
    assert_equal(variance_ratio([4, 4], [5, 8]), None)
    assert_equal(variance_ratio([3], [9]), None)
    assert_equal(variance_ratio([], []), None)

def test_rank_windows():
    assert_equal(rank_windows(DEMAND, [2, 3]), [(3, 273.967992684042), (2, 279.06666666666666)])
    assert_equal(rank_windows(DEMAND, [2]), [(2, 279.06666666666666)])
    assert_equal(rank_windows(DEMAND, []), [])
    assert_equal(rank_windows([], [1, 2]), [])
    assert_equal(rank_windows([20], [1, 2]), [])
    assert_equal(rank_windows([20, 20, 20], [3, 1, 2]), [(1, 0.0), (2, 0.0), (3, 0.0)])
    assert_equal(rank_windows([20, 22], [3, 1]), [(1, 512.0), (3, 512.0)])

def run_tests():
    """Provided runner. Use --task FUNCTION_NAME to check one target."""
    tests = {
        "variance_ratio": test_variance_ratio,
        "rank_windows": test_rank_windows,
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
