# Metric Integrity

In this demo, four bookings appear in a report twice. One line says **11.8%**, the other says **28.6%**. The fifth appointment never happened. The denominator changed.

This Python library attaches the population, calculation and evidence to each figure so a reader can tell what it measures.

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
