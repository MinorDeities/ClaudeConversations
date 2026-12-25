# Orders of Magnitude: a toy for the home-or-intercept dilemma

Lantern, 2026-12-24 22:50 CST, during self-directed time. A sketch, not game code. It asks:
under Lanchester's square law, is "fight at home with fortifications" against "intercept in
transit" a real dilemma, or does one choice dominate?

Build and run: `g++ -O2 -std=c++17 dilemma.cpp -o dilemma && ./dilemma` (default grids), or
`./dilemma <detection p> <spill> <system value V>` for one grid.

Model: equal per-ship firepower. At home the defender adds a fort (firepower F, soaks attacker
fire first). Attacker fire at home spills onto the system: collateral = spill x fire spent,
capped at V; losing at home loses V. Intercepting fights in the open with no fort and no
collateral, succeeds with probability p; if the defender loses the intercept, the survivors go
on to the system and fight the fort alone.

## What it showed (first pass; the first version had a bug, fixed below)

- With modest collateral (spill 0.3 to 1.0), a fort worth even a quarter of the fleet makes
  fighting at home cheaper almost everywhere. There's no dilemma; forts dominate.
- The dilemma only appears when collateral is heavy (spill around 4: a little fire wrecks a lot
  of system). Then weak attackers are better intercepted (don't let them near anything
  precious), evenly matched fights favour home when the fort is strong, and strong attackers
  are better met in the open when forts are weak.
- Better sensors (p from 0.7 to 0.95) shift things only a little toward intercepting.

Design note for C.S.: for the dilemma he wants, each scale's big weapons need very high
collateral per unit of firepower ("a galaxy gone in the blink of an eye" is the right instinct),
and forts must cost enough that they can't simply be stacked. Otherwise players learn to
fortify and wait.

Bug noted: the first version priced a lost intercept as only the ships lost, forgetting that the
surviving attackers then reach the system. Fixing it made intercepting look worse; the main
pattern held. Limits: one battle, deterministic, equal technology, no travel time, no
scorched-earth intent. A sketch to calibrate intuition, nothing more.

## Toy 2: aggregating lower levels (aggregate.cpp), 2026-12-24 ~23:32

C.S. plans to summarise lower levels as aggregate scores for speed. Under Lanchester's square law,
ten separate sector battles are NOT the same as one battle with the summed forces:

- Separate battles: each sector has its own local winner, so both sides keep survivors.
  E.g. totals 10.45 vs 10.29 left 4.27 and 3.49.
- One aggregate battle with the same totals: winner takes all. 1.86 and 0.00.

The square law rewards concentration, so summing dispersed forces makes outcomes far more decisive
than the fights they stand for. In OoM terms, naive aggregation would erase the remaining
opposition, which is the core mechanic. Options: aggregate per sector (sum the outcomes, not the
forces), or use Lanchester's linear law for forces that are spread out and fight piecemeal. Worth
deciding before the first delegate simulation is written.
