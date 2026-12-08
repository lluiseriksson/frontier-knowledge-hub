# Sweep #18686 — Causal Root-Cause Identifiability via Parent-Residual Mean-Shift Scores (`arXiv:2612.09795`, Cycle #1569)

- **Date:** 2026-12-08
- **Paper:** *Discovering Multiple Root Causes with Few Anomalous Samples: A Causal Graphical Approach under Mean-Shift Interventions*, `arXiv:2612.09795` (`Statistics, Causal Inference & Graphical Models (stat.ML, cs.LG, math.ST)`)
- **Contribution:** [#17419 — `contributions/2026-12-08_causal_mean_shift_root_cause/NOTE.md`](../contributions/2026-12-08_causal_mean_shift_root_cause/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18716` | **Lemma ID:** `LEM-2026-12-08-333316928`
- **Verification:** **CLEAN PASS** — python -W error verify_causal_mean_shift_root_cause.py -> CHECKS=105/105, OVERALL: ALL PASS; lean -DwarningAsError=true CausalMeanShiftRootCause.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `4ab68e1bf8f9ef1532b8906626b0a63938b6e75602838d69db5dbf8979553e71`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact matrix (I-B)^{-1} SEM verification of Example 2 showing marginal squared Z-score failure Z_3^2 - Z_2^2 = 3/10 * delta_2^2 > 0 while PRiM isolates X_2
Exact Markov-equivalence-class Cholesky precision check on Example 3 (1/2 * 2/3 * 3 = 1) reproducing root-cause absorption at delta=(1,1,0)
Exact MEC sweep under Non-Absorption verifying unique minimum-cardinality support recovery across all candidate DAGs for generic shifts
