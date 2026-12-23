# One Egg, One Seriously Upgraded Breakfast

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)
[![rank](https://make.fun/badge/estrada6189/one-egg-breakfast-upgrade/rank.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)
[![reward](https://make.fun/badge/estrada6189/one-egg-breakfast-upgrade/reward.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)

## The entry (178 characters, verified)

> Fry one egg in 1 tsp chili crisp for 90 seconds until the edges turn lacy and crisp, spoon the hot garlic-chili oil over the runny yolk, and guard the pan: someone will steal it.

## Why this one

One addition does everything: the chili crisp is the frying fat, the
seasoning, the crunch, and the sauce. Receipt detail: exactly 1 tsp,
90 seconds, lacy crisp edges, hot garlic-chili oil spooned over a runny
yolk. Escalation: the closing raises the stakes with a third party —
guard the pan, someone will steal it. Simple enough to make half-asleep
in one pan, with the strongest flavor punch of the field.

## Candidates and pairwise selection (specificity-first)

Question at each pairing: "which is most specific and feels most real?"
Generic angles that could fit any egg were discarded.

1. **Chili crisp, 1 tsp, 90 seconds, lacy edges (winner).**
2. Parmesan skirt: 2 tbsp grated Parmesan, golden lacy cheese ring.
3. Feta ring: crumbled feta fried golden around a runny yolk.
4. Miso butter scramble: glossy soft curds, savory custard.
5. Jammy 6m30s egg with Kewpie mayo and furikake.
6. Harissa butter: red smoky butter spooned over the yolk.
7. Pesto pan egg: basil oil crisps the edges, molten yolk.
8. Soy-sugar caramelized egg: mahogany sticky edges in 30 seconds.
9. Brown butter and crispy sage: restaurant smell, basted yolk.
10. Cottage-cheese scramble: fluffy curds, extra protein.

Pairwise rounds: 10 lost to 4 on craving (protein math is not flavor);
4 lost to 6 on punch (miso is subtle, harissa is not); 9 lost to 7 on
simplicity (browning butter plus sage is two tricks); 7 lost to 2 on
texture (a cheese skirt crackles, pesto only oils); 3 lost to 2 on
cleanliness (feta weeps, Parmesan crisps); 5 lost to 1 on the one-addition
rule (mayo plus furikake is two); 8 lost to 1 on craving (sweet-salty
sticky reads as a snack, chili-garlic reads as breakfast); 6 lost to 1 on
crunch (harissa butter has heat but no crisp bits); 2 lost to 1 in the
final because chili crisp delivers heat, garlic, crunch, and sauce from
a single teaspoon, and its closing — guard the pan — escalates with a
thief, while the Parmesan skirt only asks you to drag bites through yolk.

## How it works

`main.py` (stdlib only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`) after asserting it is under 180 characters,
single-line, with no URLs or hashtags.

Test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-one-egg python3 -P -s main.py
cat /tmp/out-one-egg/entry.txt
```
