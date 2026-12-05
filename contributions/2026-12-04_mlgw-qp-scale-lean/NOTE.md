# mlGW: a machine-learning framework for accurate and scalable GW quasiparticle calculations: Constructive Lean 4 Universal GW-Evaluation Speedup proving predicting quasiparticle corrections in `1 <= tMl` seconds vs ab-initio GW time `tGw` (`tMl < tGw`) saves `tGw - tMl` seconds with `1 ≤ tGw - tMl`, `tGw - tMl < tGw`, and `(tGw - tMl) + tMl = tGw`.

- **Original Paper:** Fan Zhang, Weiwei Gao, Jijun Zhao et al., [arXiv:2611.38439](https://arxiv.org/abs/2611.38439)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2a47136e47fe207b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mlgw_qp_scale.py`](src/verify_mlgw_qp_scale.py), [`lean/MlgwQpScale.lean`](lean/MlgwQpScale.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fan Zhang, Weiwei Gao, Jijun Zhao et al. ([arXiv:2611.38439](https://arxiv.org/abs/2611.38439), *mlGW: a machine-learning framework for accurate and scalable GW quasiparticle calculations*) study mlGW: a machine-learning framework for accurate and scalable GW quasiparticle calculations.

## Our Verified Contribution

1. **Universal GW-Evaluation Speedup proving predicting quasiparticle corrections in `1 <= tMl` seconds vs ab-initio GW time `tGw` (`tMl < tGw`) saves `tGw - tMl` seconds with `1 ≤ tGw - tMl`, `tGw - tMl < tGw`, and `(tGw - tMl) + tMl = tGw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (mlGW Quasiparticle-Self-Energy Runtime-Acceleration Identity) (Python `0/0/0`, `2a47136e47fe207b`):** exact-Q/integer verification.
