"""INE 315 Week 10 Session B tutorial - STUDENT STARTER.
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

def score(population):
    return [cost(tour) for tour in population]

def crossover(parent_a, parent_b, a=1, b=4):
    child = [None] * len(parent_a)
    child[0] = 0
    child[a:b] = parent_a[a:b]
    fill = [s for s in parent_b[1:] if s not in child]
    remaining = iter(fill)
    for pos in range(1, len(child)):
        if child[pos] is None:
            child[pos] = next(remaining)
    return child

def supplied_children(population, generation):
    children = []
    for k in range(len(population) - 1):
        pa = population[k]
        pb = population[(k + 1) % len(population)]
        child = crossover(pa, pb)
        i = 1 + generation % 8
        children.append(swap(child, i, i + 1))
    return children

INITIAL_POPULATION = [GREEDY.copy(), FIRST_SWAP.copy(), LOCAL.copy()]

EXPECTED_FIRST_COSTS = [42, 48, 44]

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
def select_elite(population):
    """
    Return a new list containing the lowest-cost tour from a nonempty population. On a tie
    keep the first matching tour. Raise ValueError for an empty population. Leave all
    supplied tours unchanged.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete select_elite")

# QUESTION 3 - FILL ONLY THIS BODY
def evolve_population(population, rounds):
    """
    Return (final_population, best_history). Include the initial minimum cost and one
    minimum after each round. Each round keeps one copied elite first and appends
    supplied_children(current, generation). rounds is a nonnegative integer. Raise
    ValueError for an empty population or negative rounds. Do not mutate input tours.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete evolve_population")

# PROVIDED PUBLIC CHECKS - DO NOT EDIT

def test_select_elite():
    assert_equal(select_elite(INITIAL_POPULATION), LOCAL)
    assert_equal(select_elite([GREEDY]), GREEDY)
    reversed_cycle = [0] + list(reversed(LOCAL[1:]))
    assert_equal(select_elite([LOCAL, reversed_cycle]), LOCAL)
    original = LOCAL.copy()
    elite = select_elite([original])
    elite[1], elite[2] = elite[2], elite[1]
    assert_equal(original, LOCAL)
    try:
        select_elite([])
    except ValueError:
        pass
    else:
        raise AssertionError("An empty population must raise ValueError")

def test_evolve_population():
    final, history = evolve_population(INITIAL_POPULATION, 1)
    assert_equal(score(final), EXPECTED_FIRST_COSTS)
    assert_equal(history, [42, min(EXPECTED_FIRST_COSTS)])
    final0, history0 = evolve_population(INITIAL_POPULATION, 0)
    assert_equal((final0, history0), (INITIAL_POPULATION, [42]))
    final4, history4 = evolve_population(INITIAL_POPULATION, 4)
    assert_equal(len(history4), 5)
    assert all(valid_tour(t) for t in final4)
    assert all(b <= a for a, b in zip(history4, history4[1:]))
    assert_equal(evolve_population([LOCAL], 2), ([LOCAL], [42, 42, 42]))
    original = [t.copy() for t in INITIAL_POPULATION]
    copied, _ = evolve_population(original, 0)
    copied[0][1], copied[0][2] = copied[0][2], copied[0][1]
    assert_equal(original, INITIAL_POPULATION)
    for invalid_population, rounds in [([], 1), ([LOCAL], -1)]:
        try:
            evolve_population(invalid_population, rounds)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid inputs must raise ValueError")

def run_tests():
    """Provided runner. Use --task FUNCTION_NAME to check one target."""
    tests = {
        "select_elite": test_select_elite,
        "evolve_population": test_evolve_population,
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
