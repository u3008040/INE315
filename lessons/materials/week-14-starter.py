"""INE 315 Week 14 Session B tutorial - STUDENT STARTER.
40 minutes: written 5, Question 2 code 12, Question 3 code 17, review 6.
Only the two target function bodies require student edits.
All imports, data, helpers and checks are already supplied.
Run this file, or add --task FUNCTION_NAME to check one target.
A blank starter reports TODO; the completed reference passes every task.
"""

import math
import sys

import json

# PROVIDED DATA AND HELPERS - DO NOT EDIT

NOTE = 'Press 2. Downtime 3.5 hours.'
GOOD_RESPONSE = '{"downtime_hours": 3.5, "evidence": "Downtime 3.5 hours."}'
MISSING_RESPONSE = '{"downtime_hours": null, "evidence": null}'
BAD_QUOTE_RESPONSE = '{"downtime_hours": 3.5, "evidence": "Machine down for 3.5 hours."}'

def read_response(raw):
    """Return the exact two-field JSON dictionary, or None for a parse/shape failure."""
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return None
    if not isinstance(data, dict) or set(data) != {'downtime_hours', 'evidence'}:
        return None
    return data

def valid_hours(value):
    """Accept finite, nonnegative int/float hours; reject bool and other types."""
    return type(value) in (int, float) and math.isfinite(value) and value >= 0

def minutes_from_hours(hours):
    return hours * 60

TOOLS = {'minutes_from_hours': minutes_from_hours}

def dispatch_checked(request):
    """Validate one allowed conversion request and return its result in minutes."""
    name, hours = request.get('name'), request.get('hours')
    if name not in TOOLS or not valid_hours(hours):
        raise ValueError('Invalid tool request')
    return TOOLS[name](hours)

def demo_decide(history):
    """Offline response fixture: request a conversion, then report its observation."""
    if not history:
        return {'type': 'call', 'name': 'minutes_from_hours', 'hours': 3.5}
    return {'type': 'final', 'text': f'Downtime: {history[-1]} minutes.'}

def immediate_final(history):
    """Offline response fixture with no tool request."""
    return {'type': 'final', 'text': 'No tool needed.'}

def always_call(history):
    """Offline response fixture that never supplies a final answer."""
    return {'type': 'call', 'name': 'minutes_from_hours', 'hours': 3.5}

def must_not_request(history):
    """Public zero-limit check: the workflow must not call this function."""
    raise AssertionError('decide must not run when limit is zero')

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
def check_extraction(raw, note):
    """
    Return 'ok', 'missing' or 'review' for the supplied response string. Use read_response;
    None means review. If downtime_hours is None, return missing only when evidence is also
    None, otherwise review. A numeric downtime is ok only when valid_hours is true and
    evidence is a nonblank string that appears exactly in note. All other cases return
    review.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete check_extraction")

# QUESTION 3 - FILL ONLY THIS BODY
def run_fixture_workflow(decide, limit):
    """
    Return a dictionary with status, answer, requests and observations. Start with empty
    history. Each of at most limit requests calls decide(history). A final request returns
    status 'final', its text, the number of requests including that final request, and
    history. A call request is dispatched with dispatch_checked and its result appended to
    history. If the limit is exhausted, return status 'limit', answer None, requests equal
    to limit and history. limit is a nonnegative integer; supplied requests satisfy the
    documented call/final interface.
    """
    # TODO: replace the next line with your solution.
    raise NotImplementedError("Complete run_fixture_workflow")

# PROVIDED PUBLIC CHECKS - DO NOT EDIT

def test_check_extraction():
    assert_equal(check_extraction(GOOD_RESPONSE, NOTE), 'ok')
    assert_equal(check_extraction(MISSING_RESPONSE, NOTE), 'missing')
    assert_equal(check_extraction(BAD_QUOTE_RESPONSE, NOTE), 'review')
    assert_equal(check_extraction('not JSON', NOTE), 'review')
    assert_equal(check_extraction('[]', NOTE), 'review')
    assert_equal(check_extraction('{"downtime_hours": 3.5}', NOTE), 'review')
    assert_equal(
        check_extraction(
            json.dumps({'downtime_hours': 3.5,
                        'evidence': 'Downtime 3.5 hours.', 'extra': 1}),
            NOTE),
        'review')
    for bad in [-1.0, True, '3.5', float('nan')]:
        raw = json.dumps({'downtime_hours': bad, 'evidence': 'Downtime 3.5 hours.'})
        assert_equal(check_extraction(raw, NOTE), 'review')
    raw = json.dumps({'downtime_hours': 0.0, 'evidence': 'Downtime 0 hours.'})
    assert_equal(check_extraction(raw, 'Downtime 0 hours.'), 'ok')
    raw = json.dumps({'downtime_hours': None, 'evidence': 'Downtime 3.5 hours.'})
    assert_equal(check_extraction(raw, NOTE), 'review')
    for quote in ['', '   ', None, 3.5]:
        raw = json.dumps({'downtime_hours': 3.5, 'evidence': quote})
        assert_equal(check_extraction(raw, NOTE), 'review')

def test_run_fixture_workflow():
    assert_equal(
        run_fixture_workflow(demo_decide, 3),
        {'status': 'final', 'answer': 'Downtime: 210.0 minutes.',
         'requests': 2, 'observations': [210.0]})
    assert_equal(
        run_fixture_workflow(demo_decide, 1),
        {'status': 'limit', 'answer': None,
         'requests': 1, 'observations': [210.0]})
    assert_equal(
        run_fixture_workflow(immediate_final, 3),
        {'status': 'final', 'answer': 'No tool needed.',
         'requests': 1, 'observations': []})
    assert_equal(
        run_fixture_workflow(always_call, 2),
        {'status': 'limit', 'answer': None,
         'requests': 2, 'observations': [210.0, 210.0]})
    assert_equal(
        run_fixture_workflow(must_not_request, 0),
        {'status': 'limit', 'answer': None,
         'requests': 0, 'observations': []})

def run_tests():
    """Provided runner. Use --task FUNCTION_NAME to check one target."""
    tests = {
        "check_extraction": test_check_extraction,
        "run_fixture_workflow": test_run_fixture_workflow,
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
