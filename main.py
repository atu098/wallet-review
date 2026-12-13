#!/usr/bin/env python3
"""Wallet's one-line Yelp review entry."""

# Draft notes (hand-written, candidate selection):
# Candidate 1: meditation app opened only to cancel + 2am DoorDash sushi.
#   Pros: star-rating energy, a named-feeling subscription, a timed impulse
#   buy, and a clean punchline where the app says breathe while he spends.
#   The wallet sounds put-upon but fond, not cruel, which the brief rewards.
# Candidate 2: emergency sneaker drop plus three streaming services.
#   Pros: concrete amounts and habits. Cons: two jokes compete, no sting.
# Candidate 3: gym membership untouched since March, gas-station receipts.
#   Pros: instantly understood. Cons: the unused-gym gag is stock material.
# Candidate 4: air fryer bought to save money, fries ordered to test it.
#   Pros: warm and specific. Cons: gentler, less Yelp-review venom.
# Candidate 5: candles for focus, forgotten VPN, wallet folded flat.
#   Pros: vivid image of being emptied. Cons: ending explains the joke.
# Decision: keep candidate 1. It packs subscription + impulse buy + time
# of night into one breath, and "Would not get emptied again" is pure
# Yelp phrasing flipped into the wallet's own complaint about service.
# Trimmed "monthly" to "/mo" and cut filler so the line stays snappy
# and comfortably under the 199-character gate instead of hugging it.
# Kept the single star: one-star reviews are where Yelp comedy lives.
# Stars are unicode escapes so the source stays plain ASCII while the
# output still shows real rating glyphs; len() counts each star as one
# character, matching the gate's character count, not its byte count.
# Final read-aloud check: setup, subscription, 2am sushi, breathe sting.

import os

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 Would not get emptied again: "
    "he pays $14.99/mo for a meditation app he only opens to cancel, "
    "then DoorDashes $38 sushi at 2am while it tells him to breathe."
)


def main() -> None:
    # Gate self-check: 1 to 199 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
