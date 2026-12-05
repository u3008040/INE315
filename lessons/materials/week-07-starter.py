"""INE 315 Week 07 Session B tutorial - STUDENT STARTER.
40 minutes: written 5, Question 2 code 12, Question 3 code 17, review 6.
Only the two target function bodies require student edits.
All imports, data, helpers and checks are already supplied.
Run this file, or add --task FUNCTION_NAME to check one target.
A blank starter reports TODO; the completed reference passes every task.
"""

import math
import sys

from itertools import permutations

# PROVIDED DATA AND HELPERS - DO NOT EDIT

HOURS = [[3, 5, 8, 4],
         [2, 4, 6, 7],
         [5, 6, 3, 8],
         [4, 7, 5, 6]]
SMALL_HOURS = [[4, 2, 5], [3, 6, 1], [2, 4, 3]]

def is_assignment(assignment, n):
    return (len(assignment) == n
            and all(isinstance(j, int) and 0 <= j < n
                    for j in assignment)
            and len(set(assignment)) == n)

def candidate_assignments(n):
    # A lexicographic iterator of all one-to-one column assignments.
    return permutations(range(n))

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
def assignment_cost(hours, assignment):
    """
    Return the total hours for a valid one-to-one assignment. Return None when the proposed
    job-index list is not a valid assignment for the square table. Empty hours with an empty
    assignment has cost 0.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete assignment_cost")

# QUESTION 3 - FILL ONLY THIS BODY
def best_assignment(hours):
    """
    Return (chosen_job_indices_as_list, total_hours) for the least-cost assignment. Break
    exact ties by lexicographically smaller job-index lists. For an empty square table
    return ([], 0).
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete best_assignment")

# PROVIDED PUBLIC CHECKS - DO NOT EDIT

def test_assignment_cost():
    assert_equal(assignment_cost(SMALL_HOURS, [1, 2, 0]), 5)
    assert_equal(assignment_cost(HOURS, [0, 1, 2, 3]), 16)
    assert_equal(assignment_cost(HOURS, [3, 1, 2, 0]), 15)
    assert_equal(assignment_cost([], []), 0)
    assert_equal(assignment_cost([[7]], [0]), 7)
    assert_equal(assignment_cost(HOURS, [0, 0, 2, 3]), None)
    assert_equal(assignment_cost(HOURS, [0, 1, 2, 4]), None)
    assert_equal(assignment_cost(HOURS, [0, 1]), None)

def test_best_assignment():
    assert_equal(best_assignment(HOURS), ([3, 1, 2, 0], 15))
    assert_equal(best_assignment(SMALL_HOURS), ([1, 2, 0], 5))
    assert_equal(best_assignment([]), ([], 0))
    assert_equal(best_assignment([[7]]), ([0], 7))
    assert_equal(best_assignment([[0, 0], [0, 0]]), ([0, 1], 0))
    assert_equal(best_assignment([[1.5, 3.0], [2.0, 0.5]]), ([0, 1], 2.0))

def run_tests():
    """Provided runner. Use --task FUNCTION_NAME to check one target."""
    tests = {
        "assignment_cost": test_assignment_cost,
        "best_assignment": test_best_assignment,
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
