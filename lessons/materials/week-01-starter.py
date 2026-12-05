"""INE 315 Week 01 Session B tutorial - STUDENT STARTER.
20 minutes: paper 4, shift_summary 12, review 4. days_to_reorder is optional.
Only the two target function bodies require student edits.
All imports, data, helpers and checks are already supplied.
Run this file, or add --task FUNCTION_NAME to check one target.
A blank starter reports TODO; the completed reference passes every task.
"""

import math
import sys

# PROVIDED DATA AND HELPERS - DO NOT EDIT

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
def shift_summary(outputs, target):
    """
    Return (total_units, below_target_count) for the supplied hourly outputs.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete shift_summary")

# QUESTION 3 - FILL ONLY THIS BODY
def days_to_reorder(stock, daily_use, reorder_level):
    """
    Return (days, closing_stock) when stock first reaches or falls below the reorder level.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete days_to_reorder")

# PROVIDED PUBLIC CHECKS - DO NOT EDIT

def test_shift_summary():
    assert_equal(shift_summary([52, 48, 55, 60], 50), (215, 1))
    assert_equal(shift_summary([50, 50], 50), (100, 0))
    assert_equal(shift_summary([0, 49], 50), (49, 2))
    assert_equal(shift_summary([], 50), (0, 0))
    values = [2, 5]
    shift_summary(values, 3)
    assert_equal(values, [2, 5])

def test_days_to_reorder():
    assert_equal(days_to_reorder(130, 40, 30), (3, 10))
    assert_equal(days_to_reorder(30, 40, 30), (0, 30))
    assert_equal(days_to_reorder(10, 4, 30), (0, 10))
    assert_equal(days_to_reorder(100, 25, 25), (3, 25))
    assert_equal(days_to_reorder(5, 10, 0), (1, -5))

def run_tests():
    """Provided runner. Use --task FUNCTION_NAME to check one target."""
    tests = {
        "shift_summary": test_shift_summary,
        "days_to_reorder": test_days_to_reorder,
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
