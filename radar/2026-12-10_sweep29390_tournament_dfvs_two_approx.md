# Sweep #29390 — A deterministic 2-approximation via linear programming for directed feedback vertex sets in tournaments (`arXiv:2612.15472`, Cycle #3374)

- **Date:** 2026-12-10
- **Paper:** *A deterministic 2-approximation via linear programming for directed feedback vertex sets in tournaments*, `arXiv:2612.15472` (`Data Structures and Algorithms (cs.DS); Discrete Mathematics (cs.DM)`)
- **Contribution:** [#26309 — `contributions/2026-12-10_tournament_dfvs_two_approx/NOTE.md`](../contributions/2026-12-10_tournament_dfvs_two_approx/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29295` | **Verifier SHA-256:** `97de260a9396d4328dfe263ab82115ba5303db48eef730bc24b8ddd8f8da811d`
- **Verification:** **CLEAN PASS** — `python -W error verify_tournament_dfvs_two_approx.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TournamentDfvsTwoApprox.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial-LP suites confirming triangle/pair inequalities, tight 2-approximation DFVS duality, and admissible amplification bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including dfvs_two_approximation_bound, admissible_anchor_inequality, and pair_indicator_upper (ALL_ZERO_BAD)
