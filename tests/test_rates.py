from unittest.mock import Mock

import pytest

from metric_integrity import Call, CallOutcome, Denominator
from metric_integrity.rates import answered_booking_intent_calls, booked_calls, booking_intent_calls, booking_rate


def sample():
    return [
        Call(CallOutcome.BOOKED, True),
        Call(CallOutcome.NO_ANSWER, True),
        Call(CallOutcome.NOT_BOOKING_INTENT, False),
    ]


def test_count_helpers_keep_populations_separate():
    calls = sample()
    assert booking_intent_calls(calls) == 2
    assert answered_booking_intent_calls(calls) == 1
    assert booked_calls(calls) == 1


def test_intent_rate_is_measured_against_intent_population():
    figure = booking_rate(sample(), Denominator.BOOKING_INTENT)
    assert (figure.numerator, figure.denominator) == (1, 2)
    assert figure.value == 0.5
    assert figure.safe_to_quote


def test_all_call_rate_is_not_promoted_to_primary_measured_claim():
    figure = booking_rate(sample(), Denominator.ALL_CALLS)
    assert (figure.numerator, figure.denominator) == (1, 3)
    assert figure.value == round(1 / 3, 4)
    assert not figure.safe_to_quote


@pytest.mark.parametrize("selector", [None, "", "all_calls", "booking_intent", "unknown_population", 0, object()])
def test_untyped_denominator_cannot_silently_become_an_intent_rate(selector):
    with pytest.raises(ValueError, match="denominator_must_be_a_Denominator_member"):
        booking_rate(sample(), selector)


def test_lookalike_is_not_a_supported_population():
    selector = Mock(spec=Denominator)
    assert isinstance(selector, Denominator)
    with pytest.raises(ValueError, match="denominator_must_be_a_Denominator_member"):
        booking_rate(sample(), selector)
