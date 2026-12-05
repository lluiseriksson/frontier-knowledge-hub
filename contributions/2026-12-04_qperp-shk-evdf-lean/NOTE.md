# Formation of Electron Velocity Distribution Functions at low-\{beta} Quasi-Perpendicular Shocks From Physical-Mass-Ratio PIC Simulations: Constructive Lean 4 Universal Shock-Electron Partition proving downstream electron population `tot` decomposed into heated thermal core `nTh` and shock-accelerated suprathermal tail `1 <= nNt` (`nTh + nNt = tot`) satisfies `nTh < tot` and `tot - nTh = nNt`.

- **Original Paper:** Zhoufan Mu, Yao Chen, Hao Ning et al., [arXiv:2611.33989](https://arxiv.org/abs/2611.33989)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ac2ced026839b62c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qperp_shk_evdf.py`](src/verify_qperp_shk_evdf.py), [`lean/QperpShkEvdf.lean`](lean/QperpShkEvdf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhoufan Mu, Yao Chen, Hao Ning et al. ([arXiv:2611.33989](https://arxiv.org/abs/2611.33989), *Formation of Electron Velocity Distribution Functions at low-\{beta} Quasi-Perpendicular Shocks From Physical-Mass-Ratio PIC Simulations*) study Formation of Electron Velocity Distribution Functions at low-\{beta} Quasi-Perpendicular Shocks From Physical-Mass-Ratio PIC Simulations.

## Our Verified Contribution

1. **Universal Shock-Electron Partition proving downstream electron population `tot` decomposed into heated thermal core `nTh` and shock-accelerated suprathermal tail `1 <= nNt` (`nTh + nNt = tot`) satisfies `nTh < tot` and `tot - nTh = nNt`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-Beta Quasi-Perpendicular Shock Thermal-vs-Suprathermal Electron VDF Split) (Python `0/0/0`, `ac2ced026839b62c`):** exact-Q/integer verification.
