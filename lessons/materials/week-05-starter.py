"""INE 315 Week 05 Session B tutorial - STUDENT STARTER.
40 minutes: written 5, Question 2 code 12, Question 3 code 17, review 6.
Only the two target function bodies require student edits.
All imports, data, helpers and checks are already supplied.
Run this file, or add --task FUNCTION_NAME to check one target.
A blank starter reports TODO; the completed reference passes every task.
"""

import math
import sys

# PROVIDED DATA AND HELPERS - DO NOT EDIT

class Retailer:
    def __init__(self, stock, s, S, lead):
        self.stock, self.s, self.S, self.lead = stock, s, S, lead
        self.on_order = 0
        self.arrival_day = None
        self.unmet = 0

    def receive(self, day):
        if day == self.arrival_day:
            self.stock += self.on_order
            self.on_order = 0
            self.arrival_day = None

    def sell(self, request):
        sold = min(self.stock, request)
        self.stock -= sold
        self.unmet += request - sold

    def review(self, day):
        if self.stock < self.s and self.on_order == 0:
            self.on_order = self.S - self.stock
            self.arrival_day = day + self.lead

def run_model(demand, policy):
    shop = Retailer(20, policy['s'], policy['S'], policy['lead'])
    lost, stock = [], []
    for day, request in enumerate(demand):
        before = shop.unmet
        shop.receive(day)
        shop.sell(request)
        shop.review(day)
        lost.append(shop.unmet - before)
        stock.append(shop.stock)
    return {'lost': lost, 'stock': stock}

DEMAND = [6, 5, 7, 4, 6, 8, 5, 6, 7, 5]
BASELINE = {'name': 'Baseline', 's': 10, 'S': 30, 'lead': 3}
FASTER = {'name': 'Faster', 's': 10, 'S': 30, 'lead': 1}
EARLIER = {'name': 'Earlier', 's': 15, 'S': 30, 'lead': 3}
POLICIES = [BASELINE, FASTER, EARLIER]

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
def measure_service(demand, lost):
    """
    Return a dictionary with requested units, fulfilled units and fill_rate as a fraction
    from 0 to 1. Keys are requested, fulfilled and fill_rate. For zero total demand, define
    fill_rate as 1.0.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete measure_service")

# QUESTION 3 - FILL ONLY THIS BODY
def best_policy(demand, policies):
    """
    Return (policy_name, total_lost_units, mean_end_stock) for the policy with least lost
    demand, then least mean end-of-day stock. Preserve input order on an exact tie. Return
    None if policies is empty; use mean stock 0.0 if demand is empty.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete best_policy")

# PROVIDED PUBLIC CHECKS - DO NOT EDIT

def test_measure_service():
    assert_equal(
        measure_service([6, 5, 7, 4], [0, 0, 0, 2]),
        {'requested': 22, 'fulfilled': 20, 'fill_rate': 0.9090909090909091},
    )
    assert_equal(
        measure_service([6, 5], [0, 1]),
        {'requested': 11, 'fulfilled': 10, 'fill_rate': 0.9090909090909091},
    )
    assert_equal(measure_service([4], [4]), {'requested': 4, 'fulfilled': 0, 'fill_rate': 0.0})
    assert_equal(measure_service([0, 0], [0, 0]), {'requested': 0, 'fulfilled': 0, 'fill_rate': 1.0})
    assert_equal(measure_service([], []), {'requested': 0, 'fulfilled': 0, 'fill_rate': 1.0})
    assert_equal(
        measure_service([1.5, 2.5], [0.5, 0.0]),
        {'requested': 4.0, 'fulfilled': 3.5, 'fill_rate': 0.875},
    )

def test_best_policy():
    assert_equal(best_policy(DEMAND, POLICIES), ('Faster', 0, 14.6))
    assert_equal(best_policy(DEMAND, [BASELINE]), ('Baseline', 6, 7.6))
    assert_equal(best_policy(DEMAND, []), None)
    assert_equal(best_policy([], POLICIES), ('Baseline', 0, 0.0))
    assert_equal(best_policy([0, 0], POLICIES), ('Baseline', 0, 20.0))
    assert_equal(
        best_policy(DEMAND, [dict(BASELINE, name='First'), dict(BASELINE, name='Second')]),
        ('First', 6, 7.6),
    )
    assert_equal(best_policy([100], POLICIES), ('Baseline', 80, 0.0))

def run_tests():
    """Provided runner. Use --task FUNCTION_NAME to check one target."""
    tests = {
        "measure_service": test_measure_service,
        "best_policy": test_best_policy,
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
