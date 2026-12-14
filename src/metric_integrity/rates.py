from __future__ import annotations

from collections.abc import Iterable, Iterator
from dataclasses import dataclass

from .models import Basis, Call, CallOutcome, Denominator, Figure


def _validated_calls(calls: Iterable[Call]) -> Iterator[Call]:
    for call in calls:
        if type(call) is not Call:
            raise ValueError("expected_validated_Call")
        yield call


@dataclass(frozen=True, slots=True)
class _Counts:
    total: int
    intent: int
    answered: int
    booked: int


def _count_calls(calls: Iterable[Call]) -> _Counts:
    total = intent = answered = booked = 0
    for call in _validated_calls(calls):
        total += 1
        if call.intent_flagged:
            intent += 1
            answered += call.outcome is not CallOutcome.NO_ANSWER
            booked += call.outcome is CallOutcome.BOOKED
    return _Counts(total, intent, answered, booked)


def booking_intent_calls(calls: Iterable[Call]) -> int:
    return _count_calls(calls).intent


def answered_booking_intent_calls(calls: Iterable[Call]) -> int:
    return _count_calls(calls).answered


def booked_calls(calls: Iterable[Call]) -> int:
    return _count_calls(calls).booked


def booking_rate(calls: Iterable[Call], denominator: Denominator) -> Figure:
    if not isinstance(denominator, Denominator):
        raise ValueError("denominator_must_be_a_Denominator_member")
    counts = _count_calls(calls)
    booked = counts.booked

    if denominator is Denominator.ALL_CALLS:
        base = counts.total
        label = "Booking rate vs all calls"
        population = "all calls"
        quotable = False
        quote_reason = "denominator does not match the booking-intent success claim"
    else:
        base = counts.intent
        label = "Booking rate vs calls flagged with booking intent"
        population = "calls flagged with booking intent"
        quotable = True
        quote_reason = None

    if base == 0:
        return Figure(
            None,
            Basis.UNAVAILABLE,
            label,
            display="rate",
            population=population,
            quotable=False,
            quote_reason="denominator population is empty",
        )

    return Figure(
        round(booked / base, 4),
        Basis.MEASURED,
        label,
        display="rate",
        population=population,
        numerator=booked,
        denominator=base,
        quotable=quotable,
        quote_reason=quote_reason,
    )
