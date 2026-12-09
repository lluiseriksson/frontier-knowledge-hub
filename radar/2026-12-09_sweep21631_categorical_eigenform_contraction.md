# Sweep #21631 — Categorical Semantics of Ingressing Patterns (`arXiv:2612.11091`, Cycle #2289)

- **Date:** 2026-12-09
- **Paper:** *Categorical Semantics of Ingressing Patterns*, `arXiv:2612.11091` (`Categorical Dynamics & Eigenform Contraction Horizons (cs.LO, cs.AI, q-bio.NC)`)
- **Contribution:** [#19635 — `contributions/2026-12-09_categorical_eigenform_contraction/NOTE.md`](../contributions/2026-12-09_categorical_eigenform_contraction/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21661` | **Verifier SHA-256:** `9306b2f9e797d6893c2a66ce85c799cc8f9202222a1bfac314c722ca5c67c48c`
- **Verification:** **CLEAN PASS** — `python -W error verify_categorical_eigenform_contraction.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CategoricalEigenformContraction.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q defect-perturbed eigenform Lyapunov contraction trajectories and ceiling bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including stepPot_eq_sub_margin, stepPot_two_step, and horizonSlack_step_k (ALL_ZERO_BAD)
