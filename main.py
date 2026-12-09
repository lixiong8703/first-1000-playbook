#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short playbook (<=900 characters) to /output/entry.txt:
how a newcomer with no audience and no capital makes $1,000 in the
first week with an AI agent.

The text is fixed in the source, so every run produces the same file.
No network, no dependencies, no environment secrets.
"""

import os

ENTRY = (
    "SELL AN AI RECEPTIONIST TO LOCAL BUSINESSES. No audience, no capital: "
    "the agent finds, writes and builds; you take the calls. DAY 1: Agent "
    "lists 100 dentists, salons and plumbers on Google Maps with no website "
    "chatbot, and finds each owner's email. DAYS 2-5: Agent writes each a "
    "3-line email with one fact from their site: \"I built a chatbot that "
    "answers FAQs and takes booking requests 24/7. $250, live tomorrow.\" "
    "Send 50/day from Gmail. Assume 5% reply and half close: 200 emails, "
    "10 calls, 5 sales. DAYS 3-6: Build each chatbot from the business's "
    "own FAQ page on Tidio's free plan; demo it on a call; deliver. DAY 7: "
    "Paid by bank transfer (Zelle/ACH), no platform hold. MATH: 5 x $250 = "
    "$1,250; one client backs out and 4 x $250 = $1,000. COST: $0 to start. "
    "Skip Fiverr (14-day clearance), Upwork (5-day hold) and Stripe's first "
    "payout (7-14 days). START NOW: list 10 businesses near you."
)


def main() -> None:
    # Self-check against the house gate: UTF-8 text, 1-900 characters,
    # not only white space. Fail loudly here rather than ship an invalid entry.
    assert 1 <= len(ENTRY) <= 900, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry is only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
