# Candidates — strict pairwise judging

Gate: 1–800 chars. Must-haves: inspired-by (not real formula), public notes iris/patchouli/praline-vanilla/blackcurrant/pear, grams, mixing + maceration, patch test, beginner-mixable, cosmetic-grade/dilution/flammability safety. Scoring /10: completeness, measurability, safety, beginner usability, sensory accuracy.

## A. Weighed 10ml, 20% with 15% beginner option (chosen)
Full draft: 8.0g perfumer's alcohol + praline-vanilla 0.7g, iris 0.5g, patchouli 0.3g, blackcurrant 0.3g, pear 0.2g; 0.01g scale, swirl/shake timings, 14-day maceration with daily shake, 48h rest, chill/filter/decant/label, note arc, two one-variable fixes (+0.1g patchouli / blackcurrant), patch test, flammability, cosmetic-grade-only.
Scores: 10/10/10/9/9 = 48/50. Grams sum exactly to a 10.0g batch; proportions (sweet base heaviest, bright fruits lightest) mirror the public note pyramid.

## B. Drops-based kitchen version
Full draft: '20 drops vanilla-praline, 14 iris, 8 patchouli, 8 blackcurrant, 6 pear in 10ml vodka; shake, wait a week, spray.' Patch test mentioned; no dilution %, no flammability.
Scores: 6/3/4/8/6 = 27/50. Drops vary 2–3x by oil viscosity and dropper, vodka is not perfumer's alcohol, and a week is short for patchouli/praline to marry. Loses to A on repeatability — the core of a recipe.

## C. Percentages-only perfumer style
Full draft: 'Concentrate: 35% praline-vanilla, 25% iris, 15% patchouli, 15% blackcurrant, 10% pear; dilute to 20% in ethanol; macerate 2–4 weeks.'
Scores: 7/7/3/4/8 = 29/50. Accurate ratios but a beginner must do two layers of maths with no batch size, no steps, no safety. A keeps the same ratios pre-computed into grams.

## D. Solid-perfume balm
Full draft: 'Melt 5g beeswax + 5g jojoba, stir in the five oils, pour into a tin; no alcohol, no maceration.'
Scores: 5/6/7/7/4 = 29/50. Safe and simple, but it is not a sprayable La Vie Est Belle-style perfume, kills the pear/blackcurrant sparkle, and skips maceration entirely.

## Verdict
A wins all matchups: only candidate a beginner can weigh, mix, macerate, adjust and wear safely from the text alone, at double the actionable detail of B–D. Chosen text is in main.py (778 chars).

## Revision analysis

Re-checking the verdict against the brief item by item:

- **Inspired-by, not the real formula** — A says so in its first line
  and builds only from the five publicly known notes, so it never
  claims or implies access to the proprietary composition.
- **Measurable by a beginner** — A pre-computes the concentrate ratios
  into grams for one 10 ml batch. C keeps the same ratios but makes
  the reader do two layers of percentage maths; B's drops vary with
  viscosity and dropper, so two mixers following B make two different
  perfumes.
- **Mixing and maceration** — A times each step (swirl 30s, shake 10s,
  macerate 14 days with daily shaking, chill, filter, decant, label).
  B's "wait a week" is short for patchouli and praline to marry, and
  D skips maceration entirely because a balm cannot develop the same
  top-note sparkle.
- **Adjustability** — A's two fixes (+0.1 g patchouli if too sweet,
  +0.1 g blackcurrant if flat) plus the one-note-per-batch rule turn
  a failed batch into information. None of B–D tells the mixer what
  to change next.
- **Safety** — A covers the 24-hour patch test, eyes and broken skin,
  flammability and children, dilution strength with a gentler 15%
  beginner start, and cosmetic-grade-only oils. B omits dilution and
  flammability; C omits safety altogether.

No candidate was re-scored in this revision and the chosen text was
not altered; the analysis above records why the original 48/50 verdict
stands. The script now also re-derives the batch maths at run time
(2.0 g oils + 8.0 g alcohol = 10.0 g at exactly 20%), so an accidental
edit to a gram amount would fail before writing any output.
