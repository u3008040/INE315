"""INE 315 Week 02 Session B tutorial - STUDENT STARTER.
40 minutes: written 5, Question 2 code 12, Question 3 code 17, review 6.
Only the two target function bodies require student edits.
All imports, data, helpers and checks are already supplied.
Run this file, or add --task FUNCTION_NAME to check one target.
A blank starter reports TODO; the completed reference passes every task.
"""

import math
import sys

# PROVIDED DATA AND HELPERS - DO NOT EDIT

def month_cost(orders):
    """Supplied monthly rule, in AED."""
    return 50 * orders + 100

def total_cost(plan):
    """Supplied helper for Question 3; independent of Question 2."""
    return sum(month_cost(orders) for orders in plan)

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
def plan_report(plans):
    """
    Return a dictionary mapping each plan name to its total cost in AED.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete plan_report")

# QUESTION 3 - FILL ONLY THIS BODY
def recommend_plan(plans):
    """
    Return (cheapest_name, cost_AED), keeping the first plan on a tie.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete recommend_plan")

# PROVIDED PUBLIC CHECKS - DO NOT EDIT

def test_plan_report():
    plans = {"A": [1, 2], "B": [3], "C": [2, 2]}
    assert_equal(plan_report(plans), {"A": 350, "B": 250, "C": 400})
    assert_equal(plan_report({"zero": [0, 0]}), {"zero": 200})
    assert_equal(plan_report({"empty": []}), {"empty": 0})
    assert_equal(plan_report({}), {})
    assert_equal(plans, {"A": [1, 2], "B": [3], "C": [2, 2]})

def test_recommend_plan():
    assert_equal(recommend_plan({"A": [1, 2], "B": [3]}), ("B", 250))
    assert_equal(recommend_plan({"first": [2], "second": [2]}), ("first", 200))
    assert_equal(recommend_plan({"A": [], "B": [0]}), ("A", 0))
    assert_equal(recommend_plan({}), (None, 0))
    plans = {"A": [1, 2], "B": [3]}
    recommend_plan(plans)
    assert_equal(plans, {"A": [1, 2], "B": [3]})

def run_tests():
    """Provided runner. Use --task FUNCTION_NAME to check one target."""
    tests = {
        "plan_report": test_plan_report,
        "recommend_plan": test_recommend_plan,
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
