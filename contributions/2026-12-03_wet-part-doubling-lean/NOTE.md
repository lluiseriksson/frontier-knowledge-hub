# Random polytopes under wet-part doubling: Constructive Lean 4 Universal Iterated Wet-Part Doubling w(2^k t) <= C^k w(t) & Zero-Axiom Tukey Subset Monotonicity

- **Original Paper:** Minas Pafis, [arXiv:2612.01179](https://arxiv.org/abs/2612.01179)
- **Date (UTC):** 2026-12-03T17:02:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cc9284aeab5abd64`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_wet_part_doubling.py`](src/verify_wet_part_doubling.py), [`lean/WetPartDoubling.lean`](lean/WetPartDoubling.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Minas Pafis ([arXiv:2612.01179](https://arxiv.org/abs/2612.01179), *Random polytopes under wet-part doubling*) characterize wet-part doubling via 1/N Tukey half-space depth scales and prove E f_k(P_N) ~_n N w_mu(1/N) for log-concave measures.

## Our Verified Contribution

1. **Universal Iterated Wet-Part Doubling w(2^k t) <= C^k w(t) & Zero-Axiom Tukey Subset Monotonicity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q 1D Uniform Tukey Depth & Doubling C=2 Audit (Python `0/0/0`, `cc9284aeab5abd64`):** exact-Q/integer verification.
