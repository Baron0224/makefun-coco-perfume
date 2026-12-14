"""make.fun entry: Coco Mademoiselle-inspired DIY perfume recipe (v2).

Round 1 result being revised: rank 3498/8703, judge win rate 54.5%.
Diagnosis: solid but undistinctive. Criterion 5 (a distinct idea of its
own) is the lever, plus beginner friction: counting drops across 9 oils
with no checkpoint, and hunting for perfumer's alcohol + distilled water.

Judge order: (1) on-subject DIY recipe; (2) clear ordered steps + simple
quantities a beginner can follow in an afternoon; (3) uses the notes as
described (all three layers, named); (4) ordinary easy-to-find ingredients
+ household equipment, no lab gear, no long maceration; (5) distinct
inspired-by idea of its own, not a rewritten label.

Revision candidates (0-5 per criterion, total /25):
R1 WINNER Blotter-strip layer school + layer subtotals + vodka-only +
   wrist/cuff two-way wear, split-vanilla kept.
   - subject 5, steps 5, notes 5, beginner 4, distinct 5 = 24
   (9 oils still need counting, but each layer subtotal is a checkpoint
   to recount only that layer; strips are printer paper, vodka is grocery)
R2 Seasonal citrus swap only (winter orange 8/bergamot 3, summer reverse).
   - subject 5, steps 4, notes 5, beginner 3, distinct 4 = 21
   (two arithmetic branches to track; distinct but adds confusion)
R3 Two-stage wear ritual only (wrist in morning, cuff refresh later).
   - subject 5, steps 5, notes 5, beginner 5, distinct 3 = 23
   (a wear tip alone is a thin idea; nothing teaches the layers)
R4 Half-batch 5 ml tester first, then scale up to 10 ml.
   - subject 5, steps 3, notes 5, beginner 4, distinct 4 = 21
   (double counting work; not finished in one sitting)
R5 Simplified near-equal drops for every oil (easy mnemonic).
   - subject 5, steps 5, notes 4, beginner 5, distinct 2 = 21
   (flattens the layer balance the brief describes)
R6 Fabric sachet companion (same blend on a cotton ball for a drawer).
   - subject 4, steps 4, notes 5, beginner 4, distinct 4 = 21
   (drifts from a perfume to wear; second object to make)
R7 Layer subtotals + vodka-only, no new idea.
   - subject 5, steps 5, notes 5, beginner 5, distinct 2 = 22
   (fixes friction but leaves criterion 5, the diagnosed lever, untouched)
R8 Blotter strips only, keep perfumer's alcohol + distilled water.
   - subject 5, steps 5, notes 5, beginner 3, distinct 5 = 23
   (distinct, but the shopping friction of round 1 remains)

Why R1 beats the round-1 entry: round 1 taught the layers only by order
of adding; R1 makes the beginner smell each layer on its own paper strip
and then smell 1-2-3 in sequence, so the base-heart-top structure is
experienced, not just listed -- a memorable, ownable ritual no label
rewrite has. Layer subtotals (15/13/11) turn 9-oil counting into three
checkable chunks, plain 80-proof vodka replaces the perfumer's-alcohol
hunt, and the wrist-for-warmth / cuff-for-lasting-citrus wear split gives
the finished perfume a second distinctive use. All 9 notes stay named
(Sicilian orange, May rose, white musk included), quantities stay in
drops, rest stays 48 hours, and the split-vanilla twist is kept.
739 chars, inside the 550-750 sweet spot.
"""

import os
import re
import stat

ENTRY = """Coco-inspired roller (10 ml)
You need: 10 ml roller, plain vodka (80-proof), dropper, 3 printer-paper strips. Oils below.
1. Base (15 drops): patchouli 4, vetiver 2, vanilla 3, white musk 6. Dip strip 1: warm, earthy.
2. Heart (13 drops): May rose 5, jasmine 4, lychee fragrance oil 4. Dip strip 2: floral, fruity.
3. Top (11 drops): Sicilian orange 6, bergamot 5. Dip strip 3: bright. Smell 1-2-3 in order: your scent unfolding.
4. Fill with vodka, cap, shake 20 times. Total so far 39 drops.
5. Rest 48 hours dark, shake daily. Wear two ways: 1 roll on warm wrist, 1 light roll on shirt cuff so citrus lasts.
Twist: after resting add vanilla 3 more (42 total) for a powdery finish.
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
    "perfumer's alcohol",
    "distilled water",
)

_BASE_RE = re.compile(
    r"base \((\d+) drops\): patchouli (\d+), vetiver (\d+), "
    r"vanilla (\d+), white musk (\d+)"
)
_HEART_RE = re.compile(
    r"heart \((\d+) drops\): may rose (\d+), jasmine (\d+), "
    r"lychee fragrance oil (\d+)"
)
_TOP_RE = re.compile(
    r"top \((\d+) drops\): sicilian orange (\d+), bergamot (\d+)"
)
_SOFAR_RE = re.compile(r"total so far (\d+) drops")
_TWIST_RE = re.compile(r"add vanilla (\d+) more \((\d+) total\)")


def _parse_layer(pattern, text, label):
    m = pattern.search(text)
    if not m:
        raise ValueError(f"could not parse {label} layer drops from text")
    numbers = [int(g) for g in m.groups()]
    subtotal, parts = numbers[0], numbers[1:]
    if sum(parts) != subtotal:
        raise ValueError(
            f"{label} subtotal {subtotal} != sum of its drops {parts}"
        )
    return subtotal, parts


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
    if "lychee fragrance oil" not in low:
        raise ValueError("lychee must be named as fragrance oil (the findable form)")
    # Arithmetic is parse-derived from the text, never hardcoded.
    base_total, base_parts = _parse_layer(_BASE_RE, low, "base")
    heart_total, _ = _parse_layer(_HEART_RE, low, "heart")
    top_total, _ = _parse_layer(_TOP_RE, low, "top")
    sofar_m = _SOFAR_RE.search(low)
    if not sofar_m:
        raise ValueError("entry must state the running total drops")
    sofar = int(sofar_m.group(1))
    if sofar != base_total + heart_total + top_total:
        raise ValueError(
            f"running total {sofar} != layer subtotals "
            f"{base_total}+{heart_total}+{top_total}"
        )
    twist_m = _TWIST_RE.search(low)
    if not twist_m:
        raise ValueError("entry must state the split-vanilla twist drops")
    twist_drops, grand_total = int(twist_m.group(1)), int(twist_m.group(2))
    if grand_total != sofar + twist_drops:
        raise ValueError(
            f"grand total {grand_total} != {sofar} + twist {twist_drops}"
        )
    base_vanilla = base_parts[2]
    if twist_drops != base_vanilla:
        raise ValueError(
            f"vanilla split must be even: base {base_vanilla} vs twist {twist_drops}"
        )
    if not re.search(r"\d+\s*drops", low):
        raise ValueError("entry must give a drops quantity")
    if "1." not in text:
        raise ValueError("entry must contain numbered step 1.")
    for step in ("2.", "3.", "4.", "5."):
        if step not in text:
            raise ValueError(f"entry must contain numbered step {step}")
    for strip in ("strip 1", "strip 2", "strip 3"):
        if strip not in low:
            raise ValueError(f"blotter step missing: {strip}")
    if "smell 1-2-3" not in low:
        raise ValueError("entry must include the smell-1-2-3 layer lesson")
    if "wrist" not in low or "cuff" not in low:
        raise ValueError("entry must include the wrist/cuff two-way wear")
    if "vodka" not in low:
        raise ValueError("carrier must be ordinary vodka, not a specialty hunt")
    if "48 hours" not in low and "2 days" not in low:
        raise ValueError("rest must be short: 48 hours / 2 days")
    if "patch test" not in low:
        raise ValueError("entry must include a patch-test safety line")
    for phrase in FORBIDDEN:
        if phrase in low:
            raise ValueError(f"forbidden lab/long-wait phrase: {phrase}")


def _negative_tests() -> int:
    """Every mutant must be rejected by validate(); returns mutant count."""
    mutants = [
        ENTRY.replace("Base (15 drops)", "Base (16 drops)"),
        ENTRY.replace("patchouli 4", "patchouli 5"),
        ENTRY.replace("Heart (13 drops)", "Heart (12 drops)"),
        ENTRY.replace("bergamot 5", "bergamot 6"),
        ENTRY.replace("Total so far 39 drops", "Total so far 40 drops"),
        ENTRY.replace("(42 total)", "(43 total)"),
        ENTRY.replace("add vanilla 3 more", "add vanilla 4 more"),
        ENTRY.replace("bergamot", "lemon"),
        ENTRY.replace("May rose", "rose"),
        ENTRY.replace("lychee fragrance oil", "lychee oil"),
        ENTRY.replace("Dip strip 2", "Dip strip"),
        ENTRY.replace("Smell 1-2-3", "Smell them"),
        ENTRY.replace("shirt cuff", "shirt"),
        ENTRY.replace("plain vodka (80-proof)", "perfumer's alcohol"),
        ENTRY.replace("48 hours", "2 weeks"),
        ENTRY.replace("patch test, ", ""),
        ENTRY[:400],
        ENTRY + " beaker",
    ]
    for i, mutant in enumerate(mutants):
        if mutant == ENTRY:
            raise AssertionError(f"mutant {i} did not change the entry")
        try:
            validate(mutant)
        except ValueError:
            continue
        raise AssertionError(f"mutant {i} was not rejected")
    return len(mutants)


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
