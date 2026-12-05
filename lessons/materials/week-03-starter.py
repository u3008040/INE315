"""INE 315 Week 03 Session B tutorial - STUDENT STARTER.
40 minutes: written 5, Question 2 code 12, Question 3 code 17, review 6.
Only the two target function bodies require student edits.
All imports, data, helpers and checks are already supplied.
Run this file, or add --task FUNCTION_NAME to check one target.
A blank starter reports TODO; the completed reference passes every task.
"""

import math
import sys

# PROVIDED DATA AND HELPERS - DO NOT EDIT

RECORDS = [
    {"day": 1, "machine": "M1", "units": 90, "defects": 2},
    {"day": 1, "machine": "M2", "units": 140, "defects": 4},
    {"day": 1, "machine": "M3", "units": 50, "defects": 6},
    {"day": 2, "machine": "M1", "units": 110, "defects": 2},
    {"day": 2, "machine": "M2", "units": 160, "defects": 5},
    {"day": 2, "machine": "M3", "units": 50, "defects": 4},
]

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
def group_machines(records):
    """
    Return {machine: {"units": total_units, "defects": total_defects}}.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete group_machines")

# QUESTION 3 - FILL ONLY THIS BODY
def daily_report(records):
    """
    Return (daily_units, overall_defect_rate_percent).
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete daily_report")

# PROVIDED PUBLIC CHECKS - DO NOT EDIT

def test_group_machines():
    expected = {"M1": {"units": 200, "defects": 4},
                "M2": {"units": 300, "defects": 9},
                "M3": {"units": 100, "defects": 10}}
    assert_equal(group_machines(RECORDS), expected)
    assert_equal(group_machines([]), {})
    one = [{"day": 1, "machine": "M0", "units": 0, "defects": 0}]
    assert_equal(group_machines(one), {"M0": {"units": 0, "defects": 0}})
    before = [dict(row) for row in RECORDS]
    group_machines(RECORDS)
    assert_equal(RECORDS, before)

def test_daily_report():
    assert_equal(daily_report(RECORDS), ({1: 280, 2: 320}, 23 / 600 * 100))
    assert_equal(daily_report([]), ({}, 0.0))
    rows = [{"day": 1, "machine": "A", "units": 100, "defects": 1},
            {"day": 1, "machine": "B", "units": 10, "defects": 1}]
    assert_equal(daily_report(rows), ({1: 110}, 2 / 110 * 100))
    zero = [{"day": 2, "machine": "A", "units": 0, "defects": 0}]
    assert_equal(daily_report(zero), ({2: 0}, 0.0))
    before = [dict(row) for row in RECORDS]
    daily_report(RECORDS)
    assert_equal(RECORDS, before)

def run_tests():
    """Provided runner. Use --task FUNCTION_NAME to check one target."""
    tests = {
        "group_machines": test_group_machines,
        "daily_report": test_daily_report,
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
