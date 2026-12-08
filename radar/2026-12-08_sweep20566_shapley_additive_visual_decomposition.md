# Sweep #20566 — Decomposing Language Priors and Visual Contributions in 3DQA: Where Do Answers Come From? (`arXiv:2612.11495`, Cycle #2114)

- **Date:** 2026-12-08
- **Paper:** *Decomposing Language Priors and Visual Contributions in 3DQA: Where Do Answers Come From?*, `arXiv:2612.11495` (`3DQA Attribution & Cooperative Game Theory (cs.CV, cs.CL)`)
- **Contribution:** [#18780 — `contributions/2026-12-08_shapley_additive_visual_decomposition/NOTE.md`](../contributions/2026-12-08_shapley_additive_visual_decomposition/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20596` | **Verifier SHA-256:** `85ea90ecafad63536a485a5d2e140d752ac88b3c17580490adc814d7a969d102`
- **Verification:** **CLEAN PASS** — `python -W error verify_shapley_additive_visual_decomposition.py` -> `CHECKS=10`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ShapleyAdditiveVisualDecomposition.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 10 exact-Q Shapley enumerations (n=2..4) and factorial binomial weight identities up to n=7
- Formalized 20 Init-only Lean 4.36.0 theorems including margVal_const, shapleyAvg4_unit_const, and zTotal_visual_gain (ALL_ZERO_BAD)
