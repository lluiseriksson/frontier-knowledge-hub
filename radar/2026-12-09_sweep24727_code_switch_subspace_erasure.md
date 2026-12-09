# Sweep #24727 — Multilingual Language Models Encode Code-Switches (`arXiv:2612.10056`, Cycle #2716)

- **Date:** 2026-12-09
- **Paper:** *Multilingual Language Models Encode Code-Switches*, `arXiv:2612.10056` (`Computation and Language, Orthogonal Subspace Concept Erasure & Steering (cs.CL)`)
- **Contribution:** [#22321 — `contributions/2026-12-09_code_switch_subspace_erasure/NOTE.md`](../contributions/2026-12-09_code_switch_subspace_erasure/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24632` | **Verifier SHA-256:** `b5c77fb518bbddcc57bd3bc88f5c70d7d25f367b1f10ade4463f9f79bb1eb5ff`
- **Verification:** **CLEAN PASS** — `python -W error verify_code_switch_erasure.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CodeSwitchSubspaceErasure.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 6 orthogonal subspace projections, 4 linear steering shifts invariant under deletion, and 3 odds-ratio pairs
- Formalized 20 Init-only Lean 4.36.0 theorems including eraseNum2_orthogonal, pythagorean_erasure_identity, and cauchy_schwarz_2d (ALL_ZERO_BAD)
