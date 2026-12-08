# Sweep #20524 — Short Hops, Long Plans: Training-Free Long-Horizon Planning with JEPA World Models (`arXiv:2612.11606`, Cycle #2072)

- **Date:** 2026-12-08
- **Paper:** *Short Hops, Long Plans: Training-Free Long-Horizon Planning with JEPA World Models*, `arXiv:2612.11606` (`JEPA World-Model Planning & Stability Bounds (cs.RO, cs.AI, cs.LG)`)
- **Contribution:** [#18738 — `contributions/2026-12-08_short_hops_jepa_gronwall_union/NOTE.md`](../contributions/2026-12-08_short_hops_jepa_gronwall_union/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20554` | **Verifier SHA-256:** `57b6200493f5fc50aaddba007ea96029a434ffd282376e3c3b60dab7dadd6543`
- **Verification:** **CLEAN PASS** — `python -W error verify_short_hops_jepa_gronwall_union.py` -> `CHECKS=44`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ShortHopsJepaGronwallUnion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 44 exact-Q Bernoulli union bounds across hops N in {1,2,4,8} and closed-form discrete Gronwall recurrences
- Formalized 20 Init-only Lean 4.36.0 theorems including bernoulli_two_hops, gronStep_two_steps_unit, and costSq2_symm (ALL_ZERO_BAD)
