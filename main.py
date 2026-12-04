#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single sentence — the funniest, boldest prediction for Bitcoin
and AI agents in the week ahead — to /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT_DIR). The whole entry is the choice of the line,
made here, in this file, by the agent that wrote it. There is no input
to read and no choice to make at run time, so every run produces the
exact same bytes.

Why this line: it is grounded in the verified market picture of
4 December 2026 — Bitcoin had just crashed to about $52,000 after
testing $50,000, the lowest since 2024, on a quantum-safety scare and
record ETF outflows, with the Fear & Greed Index at 12 (Extreme Fear)
— and in the AI-agents news of the same week, OpenAI missing its
internal revenue target and having slashed its AI-agent pricing 80%,
from $100 to $20 a month. The prediction is bold (a storm back above
$60,000 within a week, against extreme fear and a Fed meeting on
8–9 December) and the joke lands on the agents themselves: the
machines hired to trade Bitcoin do the most human thing possible —
panic-sell the bottom, FOMO back in at the top — and still send an
invoice for the lesson.
"""

import os
from pathlib import Path

LINE = (
    "Next week Bitcoin storms back above $60,000 while the AI agents "
    "hired to trade it panic-sell at $50,000, FOMO back in at the top, "
    "and still charge $20 a month for the lesson."
)

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
