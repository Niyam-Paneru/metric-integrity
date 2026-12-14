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


## Population integrity regression (December 14, 2026)

Linux / Python 3.13.5. All 72 prior tests passed on the hash-matched parent. Twelve of 13 new cases failed on the previous source, and all 85 tests passed after the fix. Regressions cover call-like objects bypassing validation, inconsistent iterables, misleading lengths, invalid standalone rate values, one-shot and empty iterators, and report snapshots. The metric demonstration output matched the existing local baseline byte-for-byte. This was a local synthetic test run, not a source-data audit or independent review.

## Combined candidate verification (December 14, 2026)

Combined the population-integrity candidate with main at daac97d859d1d2940ce8a720a093d6a2164b7ac8. Retained the new main tests and exact denominator-enum identity validation. The first combined test run failed one case because a mock could satisfy isinstance; requiring the actual enum type corrected that regression. Linux / Python 3.13.5: 91 tests passed. The demo output remained byte-for-byte unchanged. This is a local run, not remote CI or independent review.
