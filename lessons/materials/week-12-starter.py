"""INE 315 Week 12 Session B tutorial - STUDENT STARTER.
40 minutes: written 5, Question 2 code 12, Question 3 code 17, review 6.
Only the two target function bodies require student edits.
All imports, data, helpers and checks are already supplied.
Run this file, or add --task FUNCTION_NAME to check one target.
A blank starter reports TODO; the completed reference passes every task.
"""

import math
import sys

# PROVIDED DATA AND HELPERS - DO NOT EDIT

LABELS = ['stopped', 'running', 'checked']
HIDDEN = [1.0, 2.0]
WEIGHTS = [[0.0, 1.0, 0.0], [0.0, 0.0, 1.0]]
BIAS = [0.0, 0.0, 0.0]
ILLUSTRATIVE_LOGITS = [0.0, 1.0, 2.0]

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
def project_logits(vector, weights, bias):
    """
    Return a new list of vocabulary logits. weights[i][j] connects input feature i to
    vocabulary item j; add bias[j] to each column sum. Inputs have compatible dimensions and
    finite real entries. Empty vector and weights produce a copy of bias. Empty bias
    produces an empty list.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete project_logits")

# QUESTION 3 - FILL ONLY THIS BODY
def decode_logits(logits):
    """
    Return a dictionary with probabilities, a new list computed by stable softmax, and
    token_id, the earliest index with the largest logit. For an empty list return
    probabilities [] and token_id None. Inputs are finite real logits; do not modify them.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete decode_logits")

# PROVIDED PUBLIC CHECKS - DO NOT EDIT

def test_project_logits():
    assert_equal(project_logits(HIDDEN, WEIGHTS, BIAS), [0.0, 1.0, 2.0])
    assert_equal(project_logits([2.0, -1.0], [[1.0, 3.0], [4.0, 2.0]], [0.5, -0.5]), [-1.5, 3.5])
    assert_equal(project_logits([0.0, 0.0], WEIGHTS, [0.2, -0.1, 0.4]), [0.2, -0.1, 0.4])
    bias = [0.3, -0.4]
    out = project_logits([], [], bias)
    assert_equal(out, bias)
    assert out is not bias
    assert_equal(project_logits([1.0], [[]], []), [])
    assert_equal(HIDDEN, [1.0, 2.0])
    assert_equal(WEIGHTS, [[0.0, 1.0, 0.0], [0.0, 0.0, 1.0]])
    assert_equal(BIAS, [0.0, 0.0, 0.0])

def test_decode_logits():
    expected = {
        'probabilities': [0.09003057317038046, 0.24472847105479764,
                          0.6652409557748218],
        'token_id': 2,
    }
    assert_equal(decode_logits(ILLUSTRATIVE_LOGITS), expected)
    assert_equal(decode_logits([1000.0, 1001.0, 1002.0]), expected)
    assert_equal(decode_logits([-2.0, -1.0, 0.0]), expected)
    assert_equal(decode_logits([5.0, 5.0]), {'probabilities': [0.5, 0.5], 'token_id': 0})
    assert_equal(decode_logits([-1000.0]), {'probabilities': [1.0], 'token_id': 0})
    assert_equal(decode_logits([]), {'probabilities': [], 'token_id': None})
    scores = [0.0, 1.0, 2.0]
    result = decode_logits(scores)
    assert_close(sum(result['probabilities']), 1.0)
    assert all(value >= 0 for value in result['probabilities'])
    assert_equal(scores, [0.0, 1.0, 2.0])

def run_tests():
    """Provided runner. Use --task FUNCTION_NAME to check one target."""
    tests = {
        "project_logits": test_project_logits,
        "decode_logits": test_decode_logits,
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
