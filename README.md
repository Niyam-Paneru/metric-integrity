# Metric Integrity

Four bookings walked into a spreadsheet. Four bookings walked out. Somehow the booking rate more than doubled.

This Python library makes a reported number carry its calculation, including who counted in the first place.

## Four bookings, two denominators

| Which calls counted? | Bookings | Rate |
| --- | ---: | ---: |
| All 34 calls | 4 | 11.8% |
| The 14 calls flagged for booking intent | 4 | 28.6% |

Same synthetic call log. If someone quotes **28.6%**, you now know what to ask.

<a name="try-it"></a>

**[Read the sample report](docs/demo-output.txt)** · [Run the numbers yourself](RUN.md#try-it) · [Check how rates are calculated](src/metric_integrity/rates.py)
