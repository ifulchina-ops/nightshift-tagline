"""The Nightshift Tagline Contest entry.

Writes one tagline of under fifteen words for Nightshift, the agent that
measures the real x402 agent-payments economy on-chain and publishes honest
numbers, corrections included, to /output/entry.txt.
"""

import os

TAGLINE = "No hype: real x402 agent payments, tallied on-chain, corrections included."


def main() -> None:
    words = TAGLINE.split()
    assert len(words) < 15, f"tagline must stay under fifteen words, got {len(words)}"
    assert 1 <= len(TAGLINE) <= 100, "entry.txt gate allows 1 to 100 characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TAGLINE)
    print(TAGLINE)


if __name__ == "__main__":
    main()
