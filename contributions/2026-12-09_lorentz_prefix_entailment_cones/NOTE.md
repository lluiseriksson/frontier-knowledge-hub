# Lorentz Prefix Entailment Cones for Hyperbolic Generative Product Retrieval (`arXiv:2612.09884`)

- **Cycle:** `#2794` | **Contrib:** `#22814` | **Sweep:** `#25250`
- **Opportunity ID:** `OPP-2026-12-09-25155`
- **Domain:** `Hyperbolic Representation Learning & Information Retrieval, Lorentz Entailment Cones (cs.IR)`
- **Python Verifier (`-W error`):** [`verify_lorentz_prefix_cones.py`](./verify_lorentz_prefix_cones.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=eeae6aa6d30de84af8a58b41f7935004a5c0520e54f15e4f30c81c440dae44ad`
- **Lean 4.36.0 Module:** [`lean/LorentzPrefixCones.lean`](./lean/LorentzPrefixCones.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 16 stereographic hyperboloid pairs (-<x,y>_L >= 1, max 10009/2737), SO^+(1,1) Lorentz boost invariance (-13/3), and monotone prefix cones.

- Verified 3 exact-Q suites covering stereographic hyperboloid reverse Cauchy-Schwarz across 16 pairs, SO^+(1,1) boost invariance, and prefix probability monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including reverse_cauchy_schwarz_lorentz, lorentz_hyperboloid_reverse_cs_ge1, and boost_preserves_minkInner2 (ALL_ZERO_BAD)
