# Sweep #26774 — A solution to a problem of Burr and Erdos on perturbed sequences (`arXiv:2612.09355`, Cycle #2983)

- **Date:** 2026-12-10
- **Paper:** *A solution to a problem of Burr and Erdos on perturbed sequences*, `arXiv:2612.09355` (`Number Theory & Additive Combinatorics (math.NT)`)
- **Contribution:** [#24128 — `contributions/2026-12-10_burr_erdos_perturbed_fs/NOTE.md`](../contributions/2026-12-10_burr_erdos_perturbed_fs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26679` | **Verifier SHA-256:** `ff8d5cbb06afd78722e048d4bc7ee4450512d3bbd6958362b4b6ef976f7f4b7b`
- **Verification:** **CLEAN PASS** — `python -W error verify_burr_erdos_perturbed.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BurrErdosPerturbedFS.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact integer/rational suites covering k=1..19 Burr-Erdos gap recurrences, Brown complete finite-sum sequences, and AP modular closure
- Formalized 20 Init-only Lean 4.36.0 theorems including sumSqBefore_formula, gap_interval_step_cover, and ap_residue_invariant (ALL_ZERO_BAD)
