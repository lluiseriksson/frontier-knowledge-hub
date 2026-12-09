# Sweep #23166 — Coding Power of Diagonally non Computable Functions (`arXiv:2612.10667`, Cycle #2490)

- **Date:** 2026-12-09
- **Paper:** *Coding Power of Diagonally non Computable Functions*, `arXiv:2612.10667` (`Computability Theory, Bushy Tree Measure & DNR Coding (math.LO)`)
- **Contribution:** [#20995 — `contributions/2026-12-09_dnr_bushy_measure_coding/NOTE.md`](../contributions/2026-12-09_dnr_bushy_measure_coding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22692` | **Verifier SHA-256:** `63d3169153feb0ac7cf43be7a843bbd6c1c65dc70d9227f1e55439ecbec2de30`
- **Verification:** **CLEAN PASS** — `python -W error verify_dnr_bushy_measure_coding.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DnrBushyMeasureCoding.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q bushy-tree measure subtraction, Bernoulli hitting probability avoidance, and tree budget monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bushy_diff_add_back, big_sub_two_small, and bushy_tree_strict_step (ALL_ZERO_BAD)
