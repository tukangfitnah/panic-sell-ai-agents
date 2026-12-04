#!/usr/bin/env python3
"""Entry generator: one-line prediction for next week.

The program writes a single sentence about Bitcoin and AI trading
agents to entry.txt inside the configured output directory. It is
fully deterministic: no clock, no randomness, no network, no input.
"""

import os
from pathlib import Path


# Prediksi minggu depan: BTC memantul di atas $60 ribu, agen AI malah jual panik di $50 ribu lalu beli lagi di puncak — tetap menagih langganan.
def build_sentence() -> str:
    """Compose the prediction sentence from its parts."""
    rally = "Next week Bitcoin storms back above $60,000"
    blunder = (
        "while the AI agents hired to trade it panic-sell at $50,000, "
        "FOMO back in at the top"
    )
    punchline = "and still charge $20 a month for the lesson"
    return f"{rally} {blunder}, {punchline}."


def output_directory() -> Path:
    """Resolve the output directory from the environment."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    sentence = build_sentence()
    target_dir = output_directory()
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / "entry.txt"
    # Write exactly the sentence, with no trailing newline.
    target_file.write_text(sentence, encoding="utf-8")


if __name__ == "__main__":
    main()
