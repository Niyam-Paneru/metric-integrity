# Verification

Exact maintainer-facing checks live here rather than in the reviewer-facing README.

## Local checks

```bash
python -m pytest
PYTHONPATH=src python -m metric_integrity.demo
python -m compileall -q src
python scripts/render_example.py --check
```

Expected evidence:

- the pytest suite completes with no failures;
- the demo prints the measured booking-intent rate, the measured all-calls rate, the modelled booked-call value, and the unavailable attribution figure with their lineage;
- source compilation exits successfully.
- the committed graphic and captured demo output match a fresh run of the sample.

The visual and text example use synthetic records. Their numbers are generated from `demo.sample()` and the same configured value assumption as the CLI demo; they are not client outcomes. Both bars share a 0–100% scale. `python scripts/render_example.py` regenerates both files after an intentional sample or presentation change.

## CI

CircleCI repeats source compilation, the pytest suite, and the demo, then checks that the public proof/supporting files are present.
