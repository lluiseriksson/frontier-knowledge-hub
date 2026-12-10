# Sweep #25250 — Lorentz Prefix Entailment Cones for Hyperbolic Generative Product Retrieval (`arXiv:2612.09884`, Cycle #2794)

- **Date:** 2026-12-09
- **Paper:** *Lorentz Prefix Entailment Cones for Hyperbolic Generative Product Retrieval*, `arXiv:2612.09884` (`Hyperbolic Representation Learning & Information Retrieval, Lorentz Entailment Cones (cs.IR)`)
- **Contribution:** [#22814 — `contributions/2026-12-09_lorentz_prefix_entailment_cones/NOTE.md`](../contributions/2026-12-09_lorentz_prefix_entailment_cones/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25155` | **Verifier SHA-256:** `eeae6aa6d30de84af8a58b41f7935004a5c0520e54f15e4f30c81c440dae44ad`
- **Verification:** **CLEAN PASS** — `python -W error verify_lorentz_prefix_cones.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LorentzPrefixCones.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering stereographic hyperboloid reverse Cauchy-Schwarz across 16 pairs, SO^+(1,1) boost invariance, and prefix probability monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including reverse_cauchy_schwarz_lorentz, lorentz_hyperboloid_reverse_cs_ge1, and boost_preserves_minkInner2 (ALL_ZERO_BAD)
