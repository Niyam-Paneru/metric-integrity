"""Generate the README example from the real demo; no third-party dependencies."""

from __future__ import annotations

import argparse
from contextlib import redirect_stdout
from html import escape
from io import StringIO
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from metric_integrity import Denominator, Report  # noqa: E402
from metric_integrity.demo import ASSUMED_VALUE_PER_BOOKING, main, sample  # noqa: E402


def render_svg() -> str:
    report = Report(sample(), assumed_value_per_booking=ASSUMED_VALUE_PER_BOOKING)
    all_calls = report.booking_rate(Denominator.ALL_CALLS)
    flagged = report.booking_rate(Denominator.BOOKING_INTENT)
    value = report.modelled_value()
    recovered = report.recovered_value()
    # The sample is deliberately non-empty. A changed sample must still be chartable.
    if all_calls.value is None or flagged.value is None:
        raise ValueError("The visual example requires non-empty denominator populations")

    cards = []
    for y, title, figure, caption in [
        (170, "All calls", all_calls, "Does not answer the intent-rate question."),
        (350, "Calls flagged with booking intent", flagged,
         "Answers the rate among flagged calls."),
    ]:
        cards.append(f'''  <g transform="translate(0 {y})">
    <rect x="24" width="592" height="164" rx="16" fill="#FFFFFF" stroke="#D9D4CB"/>
    <text x="48" y="38" font-size="24" font-weight="700">{escape(title)}</text>
    <text x="48" y="77" font-size="24" fill="#65527F">{figure.numerator} / {figure.denominator}</text>
    <text x="592" y="81" text-anchor="end" font-size="42" font-weight="700">{figure.formatted_value()}</text>
    <rect x="48" y="98" width="544" height="20" rx="4" fill="#ECE5F3"/>
    <rect x="48" y="98" width="{544 * figure.value:.2f}" height="20" rx="4" fill="#65527F"/>
    <text x="48" y="146" font-size="22" fill="#595361">{escape(caption)}</text>
  </g>''')

    description = (
        f"Synthetic demo: the same {report.booked_calls} booked calls give "
        f"{all_calls.formatted_value()} across {report.total_calls} calls and "
        f"{flagged.formatted_value()} across {report.booking_intent_calls} calls flagged "
        f"with booking intent. Both bars use a 0 to 100 percent scale. "
        f"{value.formatted_value()} is modelled value, not collected revenue. "
        f"Recovered revenue is {recovered.formatted_value()}."
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="750" viewBox="0 0 640 750" role="img" aria-labelledby="title description">
  <title id="title">Same bookings. Different denominator.</title>
  <desc id="description">{escape(description)}</desc>
  <rect x="1" y="1" width="638" height="748" rx="22" fill="#F6F3EC" stroke="#D9D4CB"/>
  <g font-family="Arial, Helvetica, sans-serif" fill="#272533">
  <text x="32" y="44" font-size="22" font-weight="700" fill="#65527F">METRIC INTEGRITY / SYNTHETIC DEMO</text>
  <text x="32" y="96" font-size="38" font-weight="700">Same bookings.</text>
  <text x="32" y="140" font-size="38" font-weight="700">Different denominator.</text>
{chr(10).join(cards)}
  <text x="32" y="546" font-size="22" fill="#595361">Both bars use the same 0–100% scale.</text>
  <rect x="24" y="568" width="592" height="158" rx="16" fill="#ECE5F3"/>
  <text x="48" y="605" font-size="26" font-weight="700">{value.formatted_value()} modelled value</text>
  <text x="48" y="635" font-size="22" fill="#595361">{report.booked_calls} bookings × {ASSUMED_VALUE_PER_BOOKING:,.0f} assumed value</text>
  <text x="48" y="679" font-size="24" font-weight="700">Recovered revenue: {recovered.formatted_value()}</text>
  <text x="48" y="709" font-size="22" fill="#595361">No durable attribution join.</text>
  </g>
</svg>
'''


def generated_files() -> dict[Path, str]:
    captured = StringIO()
    with redirect_stdout(captured):
        main()
    return {
        ROOT / "docs" / "example.svg": render_svg(),
        ROOT / "docs" / "demo-output.txt": captured.getvalue(),
    }


def run() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if generated files differ")
    args = parser.parse_args()
    stale = []
    for path, content in generated_files().items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.write_text(content, encoding="utf-8", newline="\n")
            print(f"Wrote {path.relative_to(ROOT)}")
    if stale:
        print("Stale example files: " + ", ".join(stale), file=sys.stderr)
        return 1
    if args.check:
        print("Example graphic and demo output match the current code.")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
