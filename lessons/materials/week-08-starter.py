"""INE 315 Week 08 Session B tutorial - STUDENT STARTER.
40 minutes: written 5, Question 2 code 12, Question 3 code 17, review 6.
Only the two target function bodies require student edits.
All imports, data, helpers and checks are already supplied.
Run this file, or add --task FUNCTION_NAME to check one target.
A blank starter reports TODO; the completed reference passes every task.
"""

import math
import sys

from math import isclose

# PROVIDED DATA AND HELPERS - DO NOT EDIT

COSTS = [[4, 6, 9], [5, 3, 7], [6, 5, 4], [3, 8, 6], [7, 4, 5]]
CAPACITY = [40, 30, 50, 20, 30]
DEMAND = [50, 60, 40]
PLAN_550 = [[30, 0, 0], [0, 30, 0], [0, 0, 40],
            [20, 0, 0], [0, 30, 0]]
PLAN_560 = [[40, 0, 0], [0, 30, 0], [0, 0, 40],
            [10, 0, 0], [0, 30, 0]]
ZERO_PLAN = [[0, 0, 0] for _ in range(5)]
CANDIDATES = [PLAN_560, ZERO_PLAN, PLAN_550]
SMALL_COSTS = [[4, 6], [5, 3]]
SMALL_CAPACITY = [5, 5]
SMALL_DEMAND = [4, 4]
SMALL_PLAN = [[4, 0], [0, 4]]
SMALL_OTHER = [[0, 4], [4, 0]]

def is_feasible(plan, capacity, demand):
    if len(plan) != len(capacity):
        return False
    if any(len(row) != len(demand) for row in plan):
        return False
    if any(value < 0 for row in plan for value in row):
        return False
    if any(sum(row) > limit + 1e-9
           for row, limit in zip(plan, capacity)):
        return False
    for j, needed in enumerate(demand):
        received = sum(row[j] for row in plan)
        if not isclose(received, needed, rel_tol=0, abs_tol=1e-9):
            return False
    return True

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
def plan_cost(costs, plan):
    """
    Return total shipping cost in AED as the sum of plan[i][j] * costs[i][j]. This function
    calculates cost only and does not certify feasibility. Return 0 for empty matrices.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete plan_cost")

# QUESTION 3 - FILL ONLY THIS BODY
def choose_plan(costs, capacity, demand, candidates):
    """
    Return (copied_plan, total_cost_AED) for the cheapest feasible supplied candidate.
    Preserve input order on an exact cost tie. Return None if no candidate is feasible or
    candidates is empty.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete choose_plan")

# PROVIDED PUBLIC CHECKS - DO NOT EDIT

def test_plan_cost():
    assert_equal(plan_cost(SMALL_COSTS, SMALL_PLAN), 28)
    assert_equal(plan_cost(SMALL_COSTS, SMALL_OTHER), 44)
    assert_equal(plan_cost(COSTS, PLAN_550), 550)
    assert_equal(plan_cost(COSTS, ZERO_PLAN), 0)
    assert_equal(plan_cost([], []), 0)
    assert_equal(plan_cost([[2.5]], [[1.2]]), 3.0)

def test_choose_plan():
    assert_equal(
        choose_plan(COSTS, CAPACITY, DEMAND, CANDIDATES),
        ([[30, 0, 0], [0, 30, 0], [0, 0, 40], [20, 0, 0], [0, 30, 0]], 550),
    )
    assert_equal(
        choose_plan(SMALL_COSTS, SMALL_CAPACITY, SMALL_DEMAND, [SMALL_OTHER, SMALL_PLAN]),
        ([[4, 0], [0, 4]], 28),
    )
    assert_equal(choose_plan(COSTS, CAPACITY, DEMAND, [ZERO_PLAN]), None)
    assert_equal(choose_plan(COSTS, CAPACITY, DEMAND, []), None)
    assert_equal(
        choose_plan(COSTS, [40, 30, 50, 10, 30], DEMAND, CANDIDATES),
        ([[40, 0, 0], [0, 30, 0], [0, 0, 40], [10, 0, 0], [0, 30, 0]], 560),
    )
    assert_equal(choose_plan([], [], [], [[]]), ([], 0))
    assert_equal(
        choose_plan([[1, 1], [1, 1]], [1, 1], [1, 1], [[[0, 1], [1, 0]], [[1, 0], [0, 1]]]),
        ([[0, 1], [1, 0]], 2),
    )
    assert_equal(
        choose_plan(SMALL_COSTS, SMALL_CAPACITY, SMALL_DEMAND, [[[5, -1], [-1, 5]], SMALL_PLAN]),
        ([[4, 0], [0, 4]], 28),
    )

def run_tests():
    """Provided runner. Use --task FUNCTION_NAME to check one target."""
    tests = {
        "plan_cost": test_plan_cost,
        "choose_plan": test_choose_plan,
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
