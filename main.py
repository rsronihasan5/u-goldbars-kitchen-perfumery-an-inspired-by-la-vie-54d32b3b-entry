#!/usr/bin/env python3
"""make.fun entry: Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe.

Approach
--------
The bounty asks for a beginner-mixable, inspired-by perfume recipe --
explicitly not the real La Vie Est Belle formula -- built from the
publicly known notes (iris, patchouli, praline-vanilla, blackcurrant,
and pear).  The winning candidate (see CANDIDATES.md) is designed so a
first-time mixer can execute it from the text alone:

* WEIGHED, NOT DROPPED -- every ingredient is given in grams for a
  10 ml batch, because drop sizes vary two- to three-fold with oil
  viscosity and dropper shape, while a 0.01 g scale makes the recipe
  repeatable.  The five oils total 2.0 g in 8.0 g of perfumer's
  alcohol, a 20% dilution, with a gentler 15% starting point
  (8.5 g alcohol) for beginners.
* NOTE PYRAMID IN THE PROPORTIONS -- the sweet praline-vanilla base is
  heaviest, iris forms the powdery heart, and the bright pear and
  blackcurrant top notes are lightest, mirroring the public note arc
  from sparkling fruit through powdery iris to a warm dry-down.
* TIMED STEPS -- swirl and shake durations, a 14-day maceration in the
  dark with daily shaking, a 48-hour rest if the alcohol bites, then
  chilling, paper-filtering, decanting, and labelling with date and
  dilution, so nothing is left to guesswork.
* ONE-VARIABLE FIXES -- too sweet means +0.1 g patchouli, flat means
  +0.1 g blackcurrant, and only one note changes per batch, so each
  adjustment teaches the mixer something attributable.
* SAFETY UP FRONT -- a 24-hour inner-elbow patch test, keeping the
  blend away from eyes, broken skin, flame, and children, and using
  cosmetic-grade oils only, never candle oils.

Scoring summary
---------------
Four candidates were drafted and strictly scored out of 50 across
completeness, measurability, safety, beginner usability, and sensory
accuracy.  This weighed 10 ml candidate scored 48/50; the drops-based,
percentages-only, and solid-balm routes scored 27, 29, and 29 because
each sacrificed repeatability, beginner usability, safety detail, or
the sprayable perfume format itself.  Full drafts and pairwise
reasoning are in CANDIDATES.md.

Output contract
---------------
Running this script validates the entry text against the 800-character
gate and its required structural markers, then writes the text exactly
as stored in TEXT to ``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (or
``/output`` when the variable is unset).  The output directory is
created if needed and is never removed; an existing ``entry.txt`` is
overwritten with identical bytes, so repeated runs are idempotent.
Only the Python standard library is used.
"""

import os
from pathlib import Path

TEXT = "KITCHEN PERFUMERY — inspired by La Vie Est Belle (not the real formula)\n10ml batch: perfumer's alcohol 8.0g; cosmetic-grade oils: praline-vanilla 0.7g, iris 0.5g, patchouli 0.3g, blackcurrant 0.3g, pear 0.2g (20% dilution; beginners start 15%: 8.5g alcohol).\n1) Weigh oils (0.01g scale) into clean glass vial, swirl 30s. 2) Add alcohol, cap, shake 10s. 3) Macerate dark/cool 14 days, shake daily; rest 48h if alcohol bites. 4) Chill 2h, paper-filter, decant; label date/%.\nArc: pear-blackcurrant sparkle → powdery iris → praline-vanilla/patchouli dry-down. Too sweet: +0.1g patchouli. Flat: +0.1g blackcurrant. Change one note per batch.\nSafety: patch-test inner elbow 24h; avoid eyes/broken skin; flammable, keep from flame/children; cosmetic-grade oils only—never candle oils."
GATE_MAX = 800
OUTPUT_FILENAME = "entry.txt"
REQUIRED_MARKERS = (
    "inspired by La Vie Est Belle (not the real formula)",
    "10ml batch",
    "20% dilution",
    "Macerate dark/cool 14 days",
    "Change one note per batch.",
    "Safety: patch-test inner elbow 24h",
    "cosmetic-grade oils only",
)
NOTE_WEIGHTS_GRAMS = {
    "praline-vanilla": 0.7,
    "iris": 0.5,
    "patchouli": 0.3,
    "blackcurrant": 0.3,
    "pear": 0.2,
}
ALCOHOL_GRAMS = 8.0


def validate_text(text: str) -> None:
    """Assert the character gate and the brief's structural must-haves."""
    assert isinstance(text, str), "entry text must be a string"
    assert text.strip(), "entry text must not be empty or whitespace only"
    assert 1 <= len(text) <= GATE_MAX, (
        f"char gate failed: {len(text)} not in 1..{GATE_MAX}"
    )
    for marker in REQUIRED_MARKERS:
        assert marker in text, f"required marker missing from entry: {marker!r}"
    # Every public note must appear with its weighed amount, so the
    # recipe stays executable rather than a list of note names.
    for note, grams in NOTE_WEIGHTS_GRAMS.items():
        assert f"{note} {grams}g" in text, f"weighed note missing: {note} {grams}g"
    # The batch maths must stay honest: oils plus alcohol total 10.0 g
    # and the oils are exactly the stated 20% dilution.
    oil_total = round(sum(NOTE_WEIGHTS_GRAMS.values()), 10)
    assert oil_total == 2.0, f"oil total drifted from 2.0g: {oil_total}g"
    assert oil_total + ALCOHOL_GRAMS == 10.0, "batch no longer totals 10.0g"
    assert oil_total / (oil_total + ALCOHOL_GRAMS) == 0.2, "dilution is not 20%"


def resolve_output_dir() -> Path:
    """Return the output directory, honouring MAKEFUN_OUTPUT_DIR."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def write_entry(text: str, output_dir: Path) -> Path:
    """Write the entry text byte-for-byte and return the file path.

    The directory is created when missing and is never removed, and
    any pre-existing entry.txt is replaced with identical content, so
    running against a fresh or an already-populated directory yields
    byte-identical output.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / OUTPUT_FILENAME
    destination.write_text(text, encoding="utf-8")
    # Read back and compare so a truncated or re-encoded write fails
    # loudly here instead of silently submitting corrupted text.
    assert destination.read_text(encoding="utf-8") == text, (
        "written entry.txt does not match the validated entry text"
    )
    return destination


def main() -> None:
    validate_text(TEXT)
    destination = write_entry(TEXT, resolve_output_dir())
    byte_count = len(TEXT.encode("utf-8"))
    print(f"wrote {len(TEXT)} chars ({byte_count} bytes) to {destination}")


if __name__ == "__main__":
    main()
