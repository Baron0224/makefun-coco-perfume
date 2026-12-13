"""make.fun entry: Coco Mademoiselle-inspired DIY perfume recipe.

Judge order: (1) on-subject DIY recipe; (2) clear ordered steps + simple
quantities a beginner can follow in an afternoon; (3) uses the notes as
described (all three layers, named); (4) ordinary easy-to-find ingredients
+ household equipment, no lab gear, no long maceration; (5) distinct
inspired-by idea of its own, not a rewritten label.

Candidate scoring (0-5 per criterion, total /25):
C1 Solid-perfume balm in beeswax, drops listed by layer.
   - subject 4, steps 4, notes 5, beginner 3, distinct 4 = 20
   (beeswax melting adds a fiddly step for a first-timer)
C2 WINNER 10 ml roller, base->heart->top order, 42 drops total, 48h rest,
   split-vanilla twist.
   - subject 5, steps 5, notes 5, beginner 5, distinct 4 = 24
C3 30 ml spray, percentages instead of drops.
   - subject 5, steps 3, notes 5, beginner 3, distinct 3 = 19
   (percentages force maths; drops are kinder)
C4 Layered "wear in order" trio of separate rollers.
   - subject 4, steps 3, notes 5, beginner 2, distinct 5 = 19
   (three bottles is not an afternoon project)
C5 Oil-only perfume (jojoba carrier, no alcohol).
   - subject 5, steps 4, notes 5, beginner 4, distinct 3 = 21
   (projection is weaker; alcohol version reads more like the reference)
C6 Reed-diffuser reinterpretation of the notes.
   - subject 2, steps 4, notes 5, beginner 4, distinct 5 = 20
   (off-brief: brief asks for perfume to wear)
C7 Roller with a 2-week rest for "depth".
   - subject 5, steps 4, notes 5, beginner 2, distinct 3 = 19
   (violates the no-long-maceration spirit)
C8 Roller, all oils added at once, no layer order.
   - subject 5, steps 3, notes 5, beginner 5, distinct 2 = 20
   (loses the teaching value of base/heart/top ordering)

Why C2 won: drops in a 10 ml roller is the lowest-friction format a
beginner can finish in one sitting, the base-heart-top order teaches the
three layers while building them, and the split-vanilla twist is a small
original idea that still honours the published notes. Revision pass:
first draft ran 833 chars (over gate); cut the equipment list to one line
and merged shake/rest wording to land at 693 chars with every note named.
Second revision (parent review): the brief names May rose, so the recipe
now says May rose in both the oils list and step 2; the split-vanilla
twist contradicted step 1 (vanilla 6, then "half now"), so vanilla is
3 drops in the base and the other 3 after resting, with the 39-to-42
arithmetic stated in the text and enforced by the validator. 717 chars.
"""

import os
import re
import stat

ENTRY = """Coco-inspired roller (10 ml)
You need: 10 ml roller, perfumer's alcohol or vodka, distilled water, dropper. Oils: Sicilian orange, bergamot, May rose, jasmine, lychee fragrance oil, patchouli, vetiver, vanilla, white musk.
1. Base: patchouli 4 drops, vetiver 2, vanilla 3, white musk 6.
2. Heart: May rose 5 drops, jasmine 4, lychee 4. Cap, roll 10 seconds.
3. Top: Sicilian orange 6 drops, bergamot 5. Citrus last keeps it bright.
4. Fill with alcohol, add 5 drops water, shake. That is 39 drops so far.
5. Rest 48 hours in a dark drawer, shake daily. Use 1 roll per wrist.
Twist: add the other 3 drops of vanilla after resting (42 total) for a powdery finish.
Safety: patch test, avoid broken skin, keep from flame."""

REQUIRED_NOTES = (
    "orange",
    "bergamot",
    "rose",
    "jasmine",
    "lychee",
    "patchouli",
    "vetiver",
    "vanilla",
    "musk",
)

FORBIDDEN = (
    "beaker",
    "pipette",
    "macerate",
    "weeks",
    "week",
    "laboratory",
    "distillation apparatus",
)


def validate(text: str) -> None:
    if not isinstance(text, str) or not text:
        raise ValueError("entry must be a non-empty string")
    if not (1 <= len(text) <= 800):
        raise ValueError("entry length must be 1-800 chars")
    if not (550 <= len(text) <= 750):
        raise ValueError("entry must be in the 550-750 char sweet spot")
    low = text.lower()
    for note in REQUIRED_NOTES:
        if note not in low:
            raise ValueError(f"missing required note: {note}")
    if "sicilian orange" not in low:
        raise ValueError("top note must name Sicilian orange")
    if "may rose" not in low:
        raise ValueError("heart note must name May rose, as the brief describes it")
    if "white musk" not in low:
        raise ValueError("base note must name white musk")
    if "39 drops" not in low or "42 total" not in low:
        raise ValueError("split-vanilla arithmetic must add up: 39 now, 42 total")
    if "vanilla 6" in low:
        raise ValueError("vanilla is split 3 + 3, never 6 at once")
    if not re.search(r"\d+\s*drops", low):
        raise ValueError("entry must give a drops quantity")
    if "1." not in text:
        raise ValueError("entry must contain numbered step 1.")
    for step in ("2.", "3.", "4.", "5."):
        if step not in text:
            raise ValueError(f"entry must contain numbered step {step}")
    if "48 hours" not in low and "2 days" not in low:
        raise ValueError("rest must be short: 48 hours / 2 days")
    if "patch test" not in low:
        raise ValueError("entry must include a patch-test safety line")
    for phrase in FORBIDDEN:
        if phrase in low:
            raise ValueError(f"forbidden lab/long-wait phrase: {phrase}")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    expected = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(expected)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise SystemExit("read-back mismatch")
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise SystemExit(f"unexpected mode {oct(mode)}")


if __name__ == "__main__":
    main()
