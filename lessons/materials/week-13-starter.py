"""INE 315 Week 13 Session B tutorial - STUDENT STARTER.
40 minutes: written 5, Question 2 code 12, Question 3 code 17, review 6.
Only the two target function bodies require student edits.
All imports, data, helpers and checks are already supplied.
Run this file, or add --task FUNCTION_NAME to check one target.
A blank starter reports TODO; the completed reference passes every task.
"""

import math
import sys

# PROVIDED DATA AND HELPERS - DO NOT EDIT

DEMO_PROBABILITIES = [[0.1, 0.6, 0.1, 0.1, 0.1],
                      [0.1, 0.1, 0.5, 0.2, 0.1],
                      [0.1, 0.2, 0.2, 0.4, 0.1]]
DEMO_TARGETS = [1, 2, 3]

def first_max_index(values):
    """Return the earliest index with the largest value; values is nonempty."""
    best = 0
    for i in range(1, len(values)):
        if values[i] > values[best]:
            best = i
    return best

def demo_forward(prefix):
    """Offline logits fixture: ID 3 after length two, otherwise EOS ID 4."""
    row = [0.0] * 5
    row[3 if len(prefix) == 2 else 4] = 1.0
    return [row.copy() for _ in prefix]

def constant_forward(prefix):
    """Offline logits fixture: IDs 1 and 2 tie; EOS ID 4 is never largest."""
    return [[0.0, 2.0, 2.0, 0.0, 0.0] for _ in prefix]

def must_not_run(prefix):
    """Public zero-budget check: calling this helper is an error."""
    raise AssertionError('forward must not run when max_new is zero')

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
def mean_next_token_loss(probability_rows, targets):
    """
    Return the arithmetic mean of -math.log(probability_rows[i][targets[i]]) over all target
    positions, using the natural logarithm. For no targets and no rows, return 0.0. Inputs
    are valid probability rows with positive probabilities at selected target indices;
    lengths and target indices are valid. Leave inputs unchanged.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete mean_next_token_loss")

# QUESTION 3 - FILL ONLY THIS BODY
def greedy_generate(ids, forward, eos_id, max_new):
    """
    Return a new list containing the initial token IDs and at most max_new appended tokens.
    On each step call forward(current_ids), choose the earliest maximum in the final logit
    row with first_max_index, append that ID, and stop immediately after appending eos_id.
    Initial ids is nonempty, contains no EOS, and forward has the supplied list-matrix
    interface. max_new is a nonnegative integer. Leave ids unchanged.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete greedy_generate")

# PROVIDED PUBLIC CHECKS - DO NOT EDIT

def test_mean_next_token_loss():
    assert_close(mean_next_token_loss(DEMO_PROBABILITIES, DEMO_TARGETS), 0.706754512066697)
    assert_close(mean_next_token_loss([[0.5, 0.5]], [1]), 0.6931471805599453)
    assert_close(mean_next_token_loss([[0.2, 0.8]], [1]), 0.2231435513142097)
    assert_close(mean_next_token_loss([[1.0]], [0]), 0.0)
    assert_close(mean_next_token_loss([], []), 0.0)
    assert_equal(DEMO_PROBABILITIES,
                 [[0.1, 0.6, 0.1, 0.1, 0.1],
                  [0.1, 0.1, 0.5, 0.2, 0.1],
                  [0.1, 0.2, 0.2, 0.4, 0.1]])
    assert_equal(DEMO_TARGETS, [1, 2, 3])

def test_greedy_generate():
    prefix = [0, 1]
    assert_equal(greedy_generate(prefix, demo_forward, 4, 4), [0, 1, 3, 4])
    assert_equal(prefix, [0, 1])
    assert_equal(greedy_generate([0, 1], demo_forward, 4, 1), [0, 1, 3])
    assert_equal(greedy_generate([0], demo_forward, 4, 5), [0, 4])
    assert_equal(greedy_generate([0, 1], constant_forward, 4, 3), [0, 1, 1, 1, 1])
    out = greedy_generate(prefix, must_not_run, 4, 0)
    assert_equal(out, [0, 1])
    assert out is not prefix

def run_tests():
    """Provided runner. Use --task FUNCTION_NAME to check one target."""
    tests = {
        "mean_next_token_loss": test_mean_next_token_loss,
        "greedy_generate": test_greedy_generate,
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
