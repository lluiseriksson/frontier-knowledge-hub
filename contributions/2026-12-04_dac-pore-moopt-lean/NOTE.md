# When High Capacity Becomes Undeployable: Pore-Filling Constraints for Multi-Objective Optimization of Direct Air Capture Sorbents: Constructive Lean 4 Universal Pore-Volume Constraint proving sorbent total pore volume `vPore` decomposed into amine-impregnated volume `vFill` and open gas-diffusion headroom `1 <= vFree` (`vFill + vFree = vPore`) prevents pore-blocking with `vFill < vPore` and `vPore - vFill = vFree`.

- **Original Paper:** Yujie Liu, Xuehua Shen, Zuotai Zhang, [arXiv:2611.34154](https://arxiv.org/abs/2611.34154)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eaeb5e1197edf772`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dac_pore_moopt.py`](src/verify_dac_pore_moopt.py), [`lean/DacPoreMoopt.lean`](lean/DacPoreMoopt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yujie Liu, Xuehua Shen, Zuotai Zhang ([arXiv:2611.34154](https://arxiv.org/abs/2611.34154), *When High Capacity Becomes Undeployable: Pore-Filling Constraints for Multi-Objective Optimization of Direct Air Capture Sorbents*) study When High Capacity Becomes Undeployable: Pore-Filling Constraints for Multi-Objective Optimization of Direct Air Capture Sorbents.

## Our Verified Contribution

1. **Universal Pore-Volume Constraint proving sorbent total pore volume `vPore` decomposed into amine-impregnated volume `vFill` and open gas-diffusion headroom `1 <= vFree` (`vFill + vFree = vPore`) prevents pore-blocking with `vFill < vPore` and `vPore - vFill = vFree`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Direct-Air-Capture Sorbent Pore-Filling Volume-Capacity Headroom Constraint) (Python `0/0/0`, `eaeb5e1197edf772`):** exact-Q/integer verification.
