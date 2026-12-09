# Metric Integrity

I can take four bookings and turn **11.8%** into **28.6%** without making one extra booking. Same four appointments; the slide deck is having a great day.

Both percentages can be mathematically correct. The difference is what you count.

I wrote this Python module so a reported metric carries its population, calculation, evidence basis and the claim those actually justify. It makes a number show its homework.

## Four bookings, two denominators

There are **34 synthetic call records**. Fourteen are flagged with booking intent; four of those have a booked outcome. The flag is an input, not proof of a person's intent, and these records do not identify unique callers.

![The same four booked calls give 11.8% across all 34 calls or 28.6% across 14 intent-flagged calls. The example also labels 4,800 as modelled value and recovered revenue as unavailable.](docs/example.svg)

The graphic is generated from the runnable sample. [Read the actual demo output](docs/demo-output.txt) or [inspect the renderer](scripts/render_example.py).

| What somebody might say | Calculation | Can we quote it as *booking-intent success*? |
| --- | ---: | --- |
| "28.6% of intent-flagged calls have a booked outcome" | 4 / 14 | Yes, for that flagged population |
| "Our booking-intent success rate is 11.8%" | 4 / 34 | No — the denominator includes calls without an intent flag |
| "Those bookings were worth 4,800" | 4 × a configured 1,200 assumption | No — modelled, not collected revenue |
| "We recovered X in revenue" | No attribution join | No value available |

The arithmetic isn't the problem. The claim beside it is.

## Try it

Python 3.10 or newer, from the repository root:

```bash
python -m pip install -e . pytest
python -m metric_integrity.demo
python -m pytest
```

To regenerate the graphic and captured output, run `python scripts/render_example.py`. Add `--check` to verify the committed examples still match the code without rewriting them. The renderer uses only the Python standard library and this repository.

## The suspicious part

The 11.8% isn't wrong. Calling it the booking-intent success rate would be. A number doesn't have to lie; sometimes the heading volunteers.

Source to read: [rates](src/metric_integrity/rates.py), [valuation](src/metric_integrity/valuation.py), [report](src/metric_integrity/report.py), and [tests](tests/). The [verification notes](docs/verification.md) have the exact checks.

The rules are deliberately strict: a denominator of zero is unavailable; invalid value assumptions don't produce money-shaped guesses; and a "measured" basis doesn't automatically mean the result is quotable for every claim.

These are **synthetic examples**, not a client's actual calls, revenue, or outcomes. That's the whole point of including the evidence labels.
