# Metric Integrity — local guide

[Back to the project](README.md)

## Four bookings, two denominators

| Question about the synthetic call log | Calculation | Answer |
| --- | ---: | ---: |
| How many of **all calls** had a booked outcome? | 4 / 34 | **11.8%** |
| How many of the **calls flagged for booking intent** had a booked outcome? | 4 / 14 | **28.6%** |

Both rows describe the same four booked calls. The intent flag is supplied with each record. [See the generated figure](docs/example.svg).

## Try it

With Git and Python 3.10 or newer, run these in a terminal. The example uses only the standard library.

```sh
git clone https://github.com/Niyam-Paneru/metric-integrity.git
cd metric-integrity/src
python -m metric_integrity.demo
```

The demo prints both rates, their denominators and whether each can be quoted as the intent rate. It also shows why four bookings worth an *assumed* 1,200 each produce **4,800 in modelled value**, while **recovered revenue** stays unavailable without attribution.

[Read the complete output](docs/demo-output.txt) · [See the synthetic calls](src/metric_integrity/demo.py)

## Check the report

From the repository root, run `python scripts/render_example.py --check` to compare the committed figure and sample output with the code. A zero denominator yields an unavailable rate.

[Rate calculations](src/metric_integrity/rates.py) · [Valuation](src/metric_integrity/valuation.py) · [Verification](docs/verification.md)

<details>
<summary>Set up a development environment and run the tests</summary>

From the repository root, run `python -m venv .venv`.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pip install -e . pytest
.\.venv\Scripts\python.exe -m pytest
```

**macOS or Linux**

```sh
.venv/bin/python -m pip install -e . pytest
.venv/bin/python -m pytest
```

</details>


## Input integrity

Pass actual `CallOutcome` and `Basis` enum members and Boolean flags, not raw strings. Python type annotations alone do not validate runtime data. The string "false" is truthy, which previously let malformed records inflate measured booking rates.

When a rate has numerator and denominator metadata, both counts must be integers, the numerator must be within the denominator population, and the value must match the ratio (exact division or four-decimal rounding used by the rate library). Standalone figures without count metadata retain their existing behavior; they are not independent proof of a calculation. Invalid or overflowing valuation assumptions return an unavailable figure instead of an invented amount.

Regression evidence: Python 3.13.5, Linux. All 38 original tests and 34 new tests passed (72 total); 30 of the first 33 new regression cases failed on the original source. The exhaustive new test compares 18,662 figures from every ordered population of zero through five synthetic calls against a simple reference count. The existing demo output is byte-for-byte unchanged. This is a local source test, not a customer-data audit or independent reviewer. No additional runtime dependencies.

References: [Python typing runtime behavior](https://docs.python.org/3/library/typing.html), [finite-number checks](https://docs.python.org/3/library/math.html#math.isfinite).


### Consistent call populations

Rate calculations consume the input once, accumulating the total, intent, answered and booked counts together. A changing iterable or misleading length method cannot make the numerator and denominator describe different observations. Public counting functions and reports require validated Call objects; convert source records explicitly before calculation. Reports snapshot the supplied iterable; one-shot iterators are supported. Figures displayed as rates must be between zero and one, even when no counts are supplied. This is arithmetic and input integrity, not proof that source records are truthful or deduplicated.
