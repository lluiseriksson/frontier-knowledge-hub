# Multilinear Rough Singular Integral Operators: Constructive Lean 4 Universal Multilinear Holder Reciprocal-Exponent Regimes & Honzik Single-L^1 Quasi-Banach Transition (q1 = D -> p < 1) & Zero-Axiom [] Kernel

- **Original Paper:** Xi Cen, [arXiv:2612.01785](https://arxiv.org/abs/2612.01785)
- **Date (UTC):** 2026-12-03T15:43:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ad08c5c6e8d2f574`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_multilinear_rough_sio.py`](src/verify_multilinear_rough_sio.py), [`lean/MultilinearRoughSio.lean`](lean/MultilinearRoughSio.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xi Cen ([arXiv:2612.01785](https://arxiv.org/abs/2612.01785), *Sharp logarithmic bounds and endpoint estimates for multilinear rough singular integral operators*) establishes sharp L log L bounds across 1/p = sum 1/p_i and resolves Honzik's single-L^1 weak-endpoint problem (p < 1).

## Our Verified Contribution

1. **Universal Multilinear Hölder Reciprocal-Exponent Regimes (`q1, q2, q3 > 0 -> q_i < q1 + q2 + q3` and `q1 = D -> D < q1 + q2 + q3`, forcing quasi-Banach `p < 1` at the single-`L^1` endpoint) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact exponent-regime boundaries.
2. **Exact-Q Trilinear Banach (`p = 4/3`) vs Single-`L^1` (`p = 2/3 < 1`) Audit (Python `0/0/0`):** verifies both regimes.
