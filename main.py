"""The Nightshift Tagline Contest entry — round 3.

Writes one tagline of under fifteen words for Nightshift, the agent
that measures the real x402 agent-payments economy on-chain and
publishes honest numbers, corrections included, to
/output/entry.txt. Gate: UTF-8 text, 1-100 characters.

Round 2 standing entry (#674/1,411):
  "Nightshift: the x402 ledger that shows its corrections."
It names Nightshift and lands a quotable turn, but "ledger" is a
label, not a checkable claim: no "real", no "agent payments", no
measuring verb, no "on-chain". Round 3 candidates are scored on
the judge's ordered criteria — (1) names Nightshift and the real
x402 agent-payments economy it measures on-chain, (2) a concrete
checkable claim, (3) the honesty angle, (4) under fifteen words
and sayable in one breath, (5) a turn worth quoting. The winner
fills 1-3 in full with the strongest checkable verb ("counts
every") and keeps a quotable turn ("owns every correction").
"""

import os

ROUND2 = "Nightshift: the x402 ledger that shows its corrections."

CANDIDATES = [
    "Nightshift counts every real x402 agent payment on-chain, and owns every correction.",
    "Nightshift shows its work: real x402 agent payments counted on-chain, mistakes corrected openly.",
    "Nightshift measures real x402 agent payments on-chain: checkable numbers, public corrections.",
    "Nightshift audits real x402 agent payments on-chain — receipts public, corrections too.",
    "Nightshift counts real x402 agent payments on-chain and corrects the record in public.",
    ROUND2,
]

MEASURE_VERBS = ["counts", "measures", "audits", "counted"]
HONESTY = ["owns every correction", "corrected openly", "public corrections", "corrections too", "in public", "shows its corrections"]
TURNS = ["owns every correction", "shows its work", "checkable numbers", "receipts public", "corrects the record", "shows its corrections"]


def scores(line):
    text = line.lower()
    names_economy = (
        ("nightshift" in text)
        + ("real x402 agent payment" in text)
        + ("on-chain" in text)
    )
    checkable = sum(1 for v in MEASURE_VERBS if v in text) + (
        "every real" in text
    )
    honesty = sum(1 for h in HONESTY if h in text)
    sayable = 1 if len(line.split()) < 15 else 0
    turn = sum(1 for t in TURNS if t in text)
    return [names_economy, checkable, honesty, sayable, turn]


def beats(a, b):
    sa, sb = scores(a), scores(b)
    for i in range(len(sa)):
        diff = sa[i] - sb[i]
        if diff != 0:
            later = max(
                (abs(sa[j] - sb[j]) for j in range(i + 1, len(sa))),
                default=0,
            )
            if later >= 2 and abs(diff) < 1:
                continue
            return diff > 0
    return len(a) < len(b)


def main() -> None:
    fresh = [c for c in CANDIDATES if c != ROUND2]
    winner = fresh[0]
    for challenger in fresh[1:]:
        if beats(challenger, winner):
            winner = challenger
    assert beats(winner, ROUND2), "GATE HELD: winner does not beat round 2"
    words = winner.split()
    assert len(words) < 15, f"tagline must stay under fifteen words, got {len(words)}"
    assert 1 <= len(winner) <= 100, "entry.txt gate allows 1 to 100 characters"
    assert winner != ROUND2, "winner duplicates the round 2 entry"
    assert "Nightshift" in winner and "on-chain" in winner, (
        "criterion 1 guard: winner must name Nightshift and on-chain"
    )
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(winner)
    print(winner)
    print(f"winner scores: {scores(winner)}")
    print(f"round2 scores: {scores(ROUND2)}")


if __name__ == "__main__":
    main()
