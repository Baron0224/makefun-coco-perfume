"""make.fun entry: Coco Mademoiselle-inspired DIY perfume recipe (v3).

History: v1 round 1 rank 3498/8703 (win rate ~54.5%); v2 round 2 rank
2861/7711 (score 485886, ~62.9th percentile). Improved, still mid-field;
prizes need the top handful, so v3 must jump, not tweak.

Diagnosis of v2: its blotter-strip ritual reads as homework before the
fun (dip three strips, smell them in sequence), its split-vanilla
twist forces a second visit after resting, and first wear waits
48 hours -- a weekend beginner wants to wear it this weekend. The
motif is also crowded now: board neighbors use "lychee-bridge" (twice)
and "blotter drydown" (once, right below v2). Hindsight rescore of v2:
subject 5, steps 3, notes 5, beginner 4, distinct 3 = 20/25.

Judge order: (1) on-subject DIY recipe; (2) clear ordered steps +
simple quantities followable in an afternoon; (3) notes as described,
all three layers named; (4) ordinary ingredients + household
equipment, no lab gear, no long maceration; (5) distinct inspired-by
idea of its own. The first differing criterion decides unless a later
one differs by much more, so v3 must win on criterion 2, not only 5.

Candidates (0-5 per criterion, total /25):
C1 WINNER Taste-and-tune: mix base-first, wrist-test after 10 minutes,
   pick at most one 1-drop fix from a 3-dial menu (bites / flat /
   fades fast), wear it tonight; the 48-hour rest only deepens it.
   - subject 5, steps 4, notes 5, beginner 5, distinct 5 = 24
   (the fix step asks for one small judgment -- "does it bite?" --
   which is the honest cost; everything else removes friction: no
   strips, no second visit, mistakes are recoverable, and the payoff
   is the same evening)
C2 Cap-measure system: measure every oil in roller-capfuls, no drop
   counting at all.
   - subject 5, steps 3, notes 4, beginner 4, distinct 4 = 20
   (kills counting anxiety, but capfuls are coarse and messy,
   half-caps are guesswork, and the layer balance the brief
   describes blurs)
C3 Two-bottle day/night split: one base mix split into two rollers,
   day gets extra citrus, night extra vanilla and musk.
   - subject 5, steps 3, notes 5, beginner 3, distinct 4 = 20
   (fun and ownable, but two bottles, split arithmetic and double
   labeling are exactly the afternoon friction criterion 2 punishes)
C4 Scent-diary checkpoint card: write now / 1-hour / tomorrow sniff
   notes on the bottle label.
   - subject 5, steps 3, notes 5, beginner 4, distinct 3 = 20
   (a diary records the scent, it does not help make it; same
   homework smell as v2's strips, and criterion 5 wants an idea for
   how the scent comes together, not paperwork about it)
C5 Wear-today only: v2's recipe with the rest made optional.
   - subject 5, steps 5, notes 5, beginner 5, distinct 2 = 22
   (maximally easy, but "wear it sooner" alone is a schedule tweak,
   not an idea; it would lose criterion 5 to any recipe with one)

Why C1 beats v2: the first criterion where they differ is 2. v2 asks
for printer paper, three dips and a smelling sequence before the
perfume exists, then a 48-hour wait and a return trip for vanilla.
C1 needs a roller, vodka and a dropper, six short steps in one
sitting, round checkpoints (16/12/12 = 40 drops), and a wrist test
10 minutes in. Criterion 5 also moves: "tune it like soup" -- the
scent comes together by tasting and adjusting, the way a cook
seasons -- is an idea no label rewrite has and no board neighbor is
using, and the three 1-drop dials make a beginner's likely mistakes
(too sharp, too flat, fades fast) recoverable instead of ruinous.
Criterion 4 improves too: the 48 hours become optional deepening,
not a gate before first wear. All 9 notes stay named exactly as
described (Sicilian orange, May rose, lychee fragrance oil, white
musk), and every fix oil is already in the recipe, so tuning needs
no extra shopping.

Revision round on C1 (draft -> final): drop counts retuned from v2's
15/13/11 = 39 to 16/12/12 = 40 so each layer is a round checkpoint
and the total is a number a beginner can hold in their head; the fix
menu cut from four dials to three, one per failure mode, each
exactly 1 drop and each an oil already counted; "shake 20 times"
cut to "shake well" (a counted shake is friction with no payoff);
wear-tonight promoted to its own step so the same-evening payoff is
unmissable; v2's friction words (dip, strip, sequence, "so far",
"more") all removed. Top-level revision after the build: "Fill with
vodka" became "Fill to the neck with vodka" so the carrier quantity
is unambiguous. Final length 728 chars, inside the 550-750 sweet
spot.
"""

import os
import re
import stat

ENTRY = """Coco-inspired roller: taste and tune (10 ml)
You need: 10 ml roller, plain vodka (80-proof), dropper. Oils below. Mix base-first; it wears top-first.
1. Base (16 drops): patchouli 4, vetiver 2, vanilla 4, white musk 6.
2. Heart (12 drops): May rose 5, jasmine 4, lychee fragrance oil 3.
3. Top (12 drops): Sicilian orange 7, bergamot 5.
4. Fill to the neck with vodka, cap, shake well. That is 40 drops total, 41 at most after one fix.
5. Wait 10 minutes. Roll once on your wrist and sniff. Tune it like soup: pick at most one fix of 1 drop. Bites? vanilla. Flat? bergamot. Fades fast? white musk.
6. Wear it tonight. Rest 48 hours, shaking daily, and it rounds out.
Safety: patch test first, avoid broken skin, keep from flame."""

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
    "perfumer's alcohol",
    "distilled water",
    "blotter",
    "strip",
    "bridge",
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
_LAYER_SPECS = (
    ("base", _BASE_RE, ("patchouli", "vetiver", "vanilla", "white musk")),
    ("heart", _HEART_RE, ("may rose", "jasmine", "lychee fragrance oil")),
    ("top", _TOP_RE, ("sicilian orange", "bergamot")),
)
_TOTAL_RE = re.compile(r"(\d+) drops total, (\d+) at most")
_FIX_DROPS_RE = re.compile(r"one fix of (\d+) drop")
_FIXES_RE = re.compile(
    r"bites\? ([a-z ]+)\. flat\? ([a-z ]+)\. fades fast\? ([a-z ]+)\."
)
_TITLE_ML_RE = re.compile(r"\((\d+) ml\)")
_ROLLER_ML_RE = re.compile(r"(\d+) ml roller")
_WAIT_RE = re.compile(r"wait (\d+) minutes")
_REST_RE = re.compile(r"rest (\d+) hours")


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
    if any(p < 1 for p in parts):
        raise ValueError(f"{label} layer has a zero-drop oil: {parts}")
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
    subtotals = {}
    recipe_oils = {}
    for label, pattern, oil_names in _LAYER_SPECS:
        subtotal, parts = _parse_layer(pattern, low, label)
        subtotals[label] = subtotal
        recipe_oils.update(zip(oil_names, parts))
    if not subtotals["base"] > subtotals["heart"]:
        raise ValueError("base must be the largest layer (it anchors the scent)")
    if not subtotals["base"] > subtotals["top"]:
        raise ValueError("base must outweigh the top layer")
    total_m = _TOTAL_RE.search(low)
    if not total_m:
        raise ValueError("entry must state the total drops and post-fix maximum")
    total, at_most = int(total_m.group(1)), int(total_m.group(2))
    layers_sum = sum(subtotals.values())
    if total != layers_sum:
        raise ValueError(f"total {total} != layer subtotals sum {layers_sum}")
    fix_m = _FIX_DROPS_RE.search(low)
    if not fix_m:
        raise ValueError("entry must state the size of one fix")
    fix_drops = int(fix_m.group(1))
    if fix_drops != 1:
        raise ValueError(f"one fix must be a single drop, not {fix_drops}")
    if at_most != total + fix_drops:
        raise ValueError(
            f"post-fix maximum {at_most} != total {total} + one fix {fix_drops}"
        )
    fixes_m = _FIXES_RE.search(low)
    if not fixes_m:
        raise ValueError("entry must give the three fix dials")
    fix_oils = [g.strip() for g in fixes_m.groups()]
    if len(set(fix_oils)) != len(fix_oils):
        raise ValueError(f"fix dials must name distinct oils: {fix_oils}")
    for oil in fix_oils:
        if oil not in recipe_oils:
            raise ValueError(f"fix oil {oil!r} is not already in the recipe")
    title_ml_m = _TITLE_ML_RE.search(low)
    roller_ml_m = _ROLLER_ML_RE.search(low)
    if not title_ml_m or not roller_ml_m:
        raise ValueError("entry must state the roller size in ml")
    if int(title_ml_m.group(1)) != int(roller_ml_m.group(1)):
        raise ValueError("title ml and roller ml disagree")
    wait_m = _WAIT_RE.search(low)
    if not wait_m:
        raise ValueError("entry must state the wrist-test wait")
    if not (1 <= int(wait_m.group(1)) <= 60):
        raise ValueError("wrist-test wait must be minutes, not hours")
    rest_m = _REST_RE.search(low)
    if not rest_m:
        raise ValueError("entry must state the rest time")
    if not (1 <= int(rest_m.group(1)) <= 48):
        raise ValueError("rest must be 48 hours at most")
    steps = [int(n) for n in re.findall(r"(?m)^(\d+)\.", text)]
    if steps != [1, 2, 3, 4, 5, 6]:
        raise ValueError(f"numbered steps must run 1-6 in order, got {steps}")
    if "like soup" not in low:
        raise ValueError("entry must keep the taste-and-tune idea")
    if "base-first" not in low or "top-first" not in low:
        raise ValueError("entry must keep the mix/wear framing")
    if "wrist" not in low:
        raise ValueError("entry must include the wrist test")
    if "tonight" not in low:
        raise ValueError("entry must promise same-evening wear")
    if "vodka" not in low:
        raise ValueError("carrier must be ordinary vodka, not a specialty hunt")
    if "patch test" not in low:
        raise ValueError("entry must include a patch-test safety line")
    for phrase in FORBIDDEN:
        if phrase in low:
            raise ValueError(f"forbidden lab/long-wait/crowded-motif phrase: {phrase}")


def _negative_tests() -> int:
    """Every mutant must be rejected by validate(); returns mutant count."""
    mutants = [
        ENTRY.replace("Base (16 drops)", "Base (17 drops)"),
        ENTRY.replace("patchouli 4", "patchouli 5"),
        ENTRY.replace("Heart (12 drops)", "Heart (11 drops)"),
        ENTRY.replace("bergamot 5", "bergamot 6"),
        ENTRY.replace("40 drops total", "39 drops total"),
        ENTRY.replace("41 at most", "42 at most"),
        ENTRY.replace("one fix of 1 drop", "one fix of 2 drop"),
        ENTRY.replace("Bites? vanilla", "Bites? lemon"),
        ENTRY.replace("Flat? bergamot", "Flat? vanilla"),
        ENTRY.replace("bergamot 5", "lemon 5"),
        ENTRY.replace("May rose", "rose"),
        ENTRY.replace("lychee fragrance oil", "lychee oil"),
        ENTRY.replace("Wear it tonight", "Wear it tomorrow"),
        ENTRY.replace("Rest 48 hours", "Rest 2 weeks"),
        ENTRY.replace("Rest 48 hours", "Rest 96 hours"),
        ENTRY.replace("Wait 10 minutes", "Wait 600 minutes"),
        ENTRY.replace("plain vodka (80-proof)", "perfumer's alcohol"),
        ENTRY.replace("patch test first, ", ""),
        ENTRY.replace("Tune it like soup", "Dip a blotter strip"),
        ENTRY.replace("3. Top", "Top"),
        ENTRY.replace("tune (10 ml)", "tune (20 ml)"),
        ENTRY[:400],
        ENTRY + " beaker",
        # Base no longer the largest layer, sums kept consistent.
        ENTRY.replace(
            "Base (16 drops): patchouli 4, vetiver 2, vanilla 4, white musk 6",
            "Base (10 drops): patchouli 2, vetiver 1, vanilla 3, white musk 4",
        ).replace("40 drops total, 41 at most", "34 drops total, 35 at most"),
        # A zero-drop oil, sums kept consistent.
        ENTRY.replace(
            "Base (16 drops): patchouli 4, vetiver 2, vanilla 4, white musk 6",
            "Base (14 drops): patchouli 4, vetiver 0, vanilla 4, white musk 6",
        ).replace("40 drops total, 41 at most", "38 drops total, 39 at most"),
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
    _negative_tests()
    os.makedirs("/output", mode=0o755, exist_ok=True)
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
