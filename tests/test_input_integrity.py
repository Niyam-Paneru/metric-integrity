"""Fail closed on malformed metrics rather than invent measured evidence."""

import pytest

from metric_integrity import Basis, Call, CallOutcome, Denominator, Figure, Report


@pytest.mark.parametrize("flag", ["false", "true", 0, 1, None, []])
def test_intent_flag_must_be_a_boolean(flag):
    with pytest.raises(ValueError, match="intent_flagged_must_be_boolean"):
        Call(CallOutcome.BOOKED, flag)


@pytest.mark.parametrize("outcome", ["booked", "no_answer", "unknown", None])
def test_call_outcome_must_be_explicit_enum(outcome):
    with pytest.raises(ValueError, match="outcome_must_be_a_CallOutcome_member"):
        Call(outcome, True)


def test_false_flag_stays_excluded():
    report = Report([Call(CallOutcome.BOOKED, False)])
    assert report.booking_intent_calls == 0
    assert report.booked_calls == 0
    assert report.booking_rate(Denominator.BOOKING_INTENT).basis is Basis.UNAVAILABLE


@pytest.mark.parametrize("numerator,denominator,value", [(1, 100, .99), (2, 1, 1.0), (1, 100, -.01), (1, 100, 1.01)])
def test_rate_cannot_contradict_its_counts(numerator, denominator, value):
    with pytest.raises(ValueError):
        Figure(value, Basis.MEASURED, "rate", display="rate", numerator=numerator, denominator=denominator)


@pytest.mark.parametrize("num,den", [(True, 2), (1, True), (1.0, 2), (1, 2.0), (1, None), (None, 2)])
def test_lineage_counts_are_paired_integers(num, den):
    with pytest.raises(ValueError):
        Figure(.5, Basis.MEASURED, "rate", display="rate", numerator=num, denominator=den)


def test_rate_accepts_exact_and_library_rounded_lineage():
    for value in (1 / 3, round(1 / 3, 4)):
        assert Figure(value, Basis.MEASURED, "rate", display="rate", numerator=1, denominator=3).safe_to_quote


@pytest.mark.parametrize("field,value", [("basis", "measured"), ("quotable", "false"), ("quotable", 1), ("value", True), ("value", "1"), ("value", 10**400)])
def test_figure_rejects_nonconforming_runtime_types(field, value):
    fields = {"value": .5, "basis": Basis.MEASURED, "label": "number"}
    fields[field] = value
    with pytest.raises(ValueError):
        Figure(**fields)


@pytest.mark.parametrize("assumption", [True, "1200", None, 10**400, 1e308])
def test_invalid_or_overflowing_valuation_stays_unavailable(assumption):
    figure = Report([Call(CallOutcome.BOOKED, True)] * 2, assumed_value_per_booking=assumption).modelled_value()
    assert figure.value is None
    assert figure.basis is Basis.UNAVAILABLE
    assert not figure.safe_to_quote


def test_small_call_populations_match_reference_counts():
    from itertools import product

    states = list(product(CallOutcome, [False, True]))
    for length in range(6):
        for records in product(states, repeat=length):
            report = Report([Call(outcome, flag) for outcome, flag in records])
            booked = records.count((CallOutcome.BOOKED, True))
            for denominator in Denominator:
                base = length if denominator is Denominator.ALL_CALLS else sum(flag for _, flag in records)
                figure = report.booking_rate(denominator)
                if base:
                    assert (figure.numerator, figure.denominator, figure.value) == (booked, base, round(booked / base, 4))
                    assert figure.safe_to_quote == (denominator is Denominator.BOOKING_INTENT)
                else:
                    assert figure.value is None and figure.basis is Basis.UNAVAILABLE
                    assert not figure.safe_to_quote
