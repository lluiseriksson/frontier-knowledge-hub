# Multivariate Time Series Causal Foundation Model with In-Context Learning: Constructive Lean 4 Universal Acyclic Causal-Graph Edge Bound proving that for `d` multivariate channels with acyclic contemporaneous edge count `e` satisfying `2 * e <= d * (d - 1)`, `2 * e` stays strictly below `d * d` whenever `1 <= d`

- **Original Paper:** Mehmet Yigit Balik, Pekka Marttinen, Harri Lähdesmäki, [arXiv:2612.05159](https://arxiv.org/abs/2612.05159)
- **Date (UTC):** 2026-12-04T19:00:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ba52f686a12fba62`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mv_causal_ts_fm.py`](src/verify_mv_causal_ts_fm.py), [`lean/MvCausalTsFm.lean`](lean/MvCausalTsFm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mehmet Yigit Balik, Pekka Marttinen, Harri Lähdesmäki ([arXiv:2612.05159](https://arxiv.org/abs/2612.05159), *Multivariate Time Series Causal Foundation Model with In-Context Learning*) study Multivariate Time Series Causal Foundation Model with In-Context Learning.

## Our Verified Contribution

1. **Universal Acyclic Causal-Graph Edge Bound proving that for `d` multivariate channels with acyclic contemporaneous edge count `e` satisfying `2 * e <= d * (d - 1)`, `2 * e` stays strictly below `d * d` whenever `1 <= d` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multivariate Time-Series Causal DAG Maximum-Edge Scaling Bound) (Python `0/0/0`, `ba52f686a12fba62`):** exact-Q/integer verification.
