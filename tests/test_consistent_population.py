from types import SimpleNamespace

import pytest

from metric_integrity import Basis, Call, CallOutcome, Denominator, Figure, Report
from metric_integrity.rates import booking_intent_calls, answered_booking_intent_calls, booked_calls, booking_rate
from metric_integrity.valuation import modelled_value


@pytest.mark.parametrize("build", [Report, booking_intent_calls, answered_booking_intent_calls,
    booked_calls, lambda calls: booking_rate(calls, Denominator.ALL_CALLS),
    lambda calls: modelled_value(calls, 10)])
def test_call_like_objects_do_not_bypass_validation(build):
    fake = SimpleNamespace(intent_flagged="false", outcome=CallOutcome.BOOKED)
    with pytest.raises(ValueError, match="expected_validated_Call"):
        build([fake])


class ChangingPopulation:
    def __init__(self):
        self.reads = 0
    def __iter__(self):
        self.reads += 1
        return iter([Call(CallOutcome.BOOKED, True), Call(CallOutcome.NO_ANSWER, True)]
                    if self.reads == 1 else [Call(CallOutcome.BOOKED, True)] * 10)
    def __len__(self):
        return 999


@pytest.mark.parametrize("denominator", list(Denominator))
def test_rate_uses_one_observation_of_population(denominator):
    calls = ChangingPopulation()
    result = booking_rate(calls, denominator)
    assert (result.numerator, result.denominator, result.value) == (1, 2, .5)
    assert calls.reads == 1


@pytest.mark.parametrize("value", [-.01, 1.01, 99])
def test_rate_without_counts_cannot_exceed_probability_bounds(value):
    with pytest.raises(ValueError, match="rate_outside_unit_interval"):
        Figure(value, Basis.MEASURED, "rate", display="rate")


def test_single_pass_iterator_and_empty_population():
    calls = [Call(CallOutcome.BOOKED, True), Call(CallOutcome.NO_ANSWER, True)]
    assert booking_rate(iter(calls), Denominator.BOOKING_INTENT).value == .5
    assert booking_rate(iter(()), Denominator.ALL_CALLS).basis is Basis.UNAVAILABLE


def test_report_detaches_from_original_collection():
    calls = [Call(CallOutcome.BOOKED, True)]
    report = Report(calls)
    calls.append(Call(CallOutcome.NO_ANSWER, True))
    assert report.booking_rate(Denominator.ALL_CALLS).value == 1
    assert report.total_calls == 1
