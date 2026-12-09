# Multilingual Language Models Encode Code-Switches (`arXiv:2612.10056`)

- **Cycle:** `#2716` | **Contrib:** `#22321` | **Sweep:** `#24727`
- **Opportunity ID:** `OPP-2026-12-09-24632`
- **Domain:** `Computation and Language, Orthogonal Subspace Concept Erasure & Steering (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_code_switch_erasure.py`](./verify_code_switch_erasure.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b5c77fb518bbddcc57bd3bc88f5c70d7d25f367b1f10ade4463f9f79bb1eb5ff`
- **Lean 4.36.0 Module:** [`lean/CodeSwitchSubspaceErasure.lean`](./lean/CodeSwitchSubspaceErasure.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies orthogonal concept erasure P_perp^2 = P_perp, Pythagorean norm conservation, injection-invariance, and reciprocal odds-ratio bias.

- Verified 3 exact-Q suites covering 6 orthogonal subspace projections, 4 linear steering shifts invariant under deletion, and 3 odds-ratio pairs
- Formalized 20 Init-only Lean 4.36.0 theorems including eraseNum2_orthogonal, pythagorean_erasure_identity, and cauchy_schwarz_2d (ALL_ZERO_BAD)
