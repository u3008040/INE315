"""INE 315 Week 04 Session B tutorial - STUDENT STARTER.
40 minutes: written 5, Question 2 code 12, Question 3 code 17, review 6.
Only the two target function bodies require student edits.
All imports, data, helpers and checks are already supplied.
Run this file, or add --task FUNCTION_NAME to check one target.
A blank starter reports TODO; the completed reference passes every task.
"""

import math
import sys

# PROVIDED DATA AND HELPERS - DO NOT EDIT

class Facility:
    """Complete tutorial fixture; its initializer is simplified for this task."""
    def __init__(self, name, capacity, is_open=False):
        self.name = name
        self.capacity = capacity
        self.is_open = is_open

    def usable_capacity(self):
        return self.capacity if self.is_open else 0

class StaffedFacility(Facility):
    """Child class with a staffing limit on usable capacity."""
    def __init__(self, name, capacity, staffed_capacity, is_open=False):
        super().__init__(name, capacity, is_open)
        self.staffed_capacity = staffed_capacity

    def usable_capacity(self):
        return min(super().usable_capacity(), self.staffed_capacity)

class Inventory:
    def __init__(self, stock):
        self.stock = stock

    def sell(self, demand):
        sold = min(self.stock, demand)
        self.stock -= sold
        return demand - sold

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
def capacity_report(facilities):
    """
    Return (installed_capacity, usable_capacity) without changing any site.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete capacity_report")

# QUESTION 3 - FILL ONLY THIS BODY
def inventory_history(initial_stock, demands):
    """
    Return a list of (day, closing_stock, lost_demand) numerical snapshots.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete inventory_history")

# PROVIDED PUBLIC CHECKS - DO NOT EDIT

def test_capacity_report():
    sites = [Facility("A", 500, True), Facility("B", 800, False)]
    assert_equal(capacity_report(sites), (1300, 500))
    assert_equal([site.is_open for site in sites], [True, False])
    assert_equal(capacity_report([]), (0, 0))
    assert_equal(capacity_report([Facility("C", 20, False)]), (20, 0))
    assert_equal(capacity_report([Facility("D", 0, True)]), (0, 0))
    mixed = [
        Facility("A", 500, True),
        StaffedFacility("B", 800, 350, True),
        StaffedFacility("C", 100, 80),
    ]
    assert_equal(capacity_report(mixed), (1400, 850))
    assert_equal(
        [(site.name, site.capacity, site.is_open) for site in mixed],
        [("A", 500, True), ("B", 800, True), ("C", 100, False)],
    )
    assert_equal([site.staffed_capacity for site in mixed[1:]], [350, 80])

def test_inventory_history():
    expected = [(1, 6, 0), (2, 0, 3), (3, 0, 2)]
    assert_equal(inventory_history(10, [4, 9, 2]), expected)
    assert_equal(inventory_history(10, [4, 9, 2]), expected)
    assert_equal(inventory_history(0, [3]), [(1, 0, 3)])
    assert_equal(inventory_history(5, [5, 0]), [(1, 0, 0), (2, 0, 0)])
    assert_equal(inventory_history(10, []), [])
    demands = [1, 2]
    inventory_history(10, demands)
    assert_equal(demands, [1, 2])

def run_tests():
    """Provided runner. Use --task FUNCTION_NAME to check one target."""
    tests = {
        "capacity_report": test_capacity_report,
        "inventory_history": test_inventory_history,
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
