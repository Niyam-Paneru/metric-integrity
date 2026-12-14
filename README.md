# Metric Integrity

**Did the booking rate more than double?** In this example, nobody booked another appointment. Someone changed the denominator.

[Try switching the denominator](https://niyampaneru.me/#metrics) · [Read the Python calculation](src/metric_integrity/rates.py)

## Four bookings, two denominators

| Which calls counted? | Calculation | Rate |
| --- | ---: | ---: |
| All calls | 4 ÷ 34 | 11.8% |
| Only calls flagged for booking intent | 4 ÷ 14 | 28.6% |

Both figures come from the [same synthetic call log](src/metric_integrity/demo.py). Only the second answers “What share of calls flagged for booking ended in a booking?” The flag comes from the input.

The Python library keeps the population, calculation and assumptions with each figure. A zero denominator gives an unavailable result. An unknown denominator raises an error. A modelled booking value stays separate from measured revenue.

<a name="try-it"></a>

[Read the full report](docs/demo-output.txt) · [Run it locally](RUN.md#try-it) · [Check the edge cases](tests/test_rates.py)
