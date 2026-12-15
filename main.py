#!/usr/bin/env python3
"""make.fun entry: Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe"""
import os
from pathlib import Path

TEXT = "KITCHEN PERFUMERY — inspired by La Vie Est Belle (not the real formula)\n10ml batch: perfumer's alcohol 8.0g; cosmetic-grade oils: praline-vanilla 0.7g, iris 0.5g, patchouli 0.3g, blackcurrant 0.3g, pear 0.2g (20% dilution; beginners start 15%: 8.5g alcohol).\n1) Weigh oils (0.01g scale) into clean glass vial, swirl 30s. 2) Add alcohol, cap, shake 10s. 3) Macerate dark/cool 14 days, shake daily; rest 48h if alcohol bites. 4) Chill 2h, paper-filter, decant; label date/%.\nArc: pear-blackcurrant sparkle → powdery iris → praline-vanilla/patchouli dry-down. Too sweet: +0.1g patchouli. Flat: +0.1g blackcurrant. Change one note per batch.\nSafety: patch-test inner elbow 24h; avoid eyes/broken skin; flammable, keep from flame/children; cosmetic-grade oils only—never candle oils."
GATE_MAX = 800

def main() -> None:
    assert 1 <= len(TEXT) <= GATE_MAX, f"char gate failed: {len(TEXT)} not in 1..{GATE_MAX}"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(f"wrote {len(TEXT)} chars to {out / 'entry.txt'}")

if __name__ == "__main__":
    main()
