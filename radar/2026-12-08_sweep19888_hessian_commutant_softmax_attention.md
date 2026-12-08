# Sweep #19888 — Exact Hessian-Commutant Learning of Orthogonal Multi-Head Softmax Attention (`arXiv:2612.11244`, Cycle #1881)

- **Date:** 2026-12-08
- **Paper:** *Exact Hessian-Commutant Learning of Orthogonal Multi-Head Softmax Attention*, `arXiv:2612.11244` (`Deep Learning Theory & Commutant Algebras (cs.LG)`)
- **Contribution:** [#18392 — `contributions/2026-12-08_hessian_commutant_softmax_attention/NOTE.md`](../contributions/2026-12-08_hessian_commutant_softmax_attention/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19918` | **Verifier SHA-256:** `0033faff1c35deb020fe517e91868eab2bea7c51208bb9ad65cab14908253de1`
- **Verification:** **CLEAN PASS** — `python -W error verify_hessian_commutant_softmax_attention.py` -> `CHECKS=24`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HessianCommutantSoftmaxAttention.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q 4x4 2-head Hessian orthogonality P_1 M_j P_2 = 0, commutant invariance C(M)={c1 P1 + c2 P2}, cross-block non-commutativity, and H=3 moment separation
- Formalized 20 Init-only Lean 4.36.0 theorems for moment separation threshold R_H=(H-1)C(H,2), rank-2 generator symmetry, and query call bounds (ALL_ZERO_BAD)
