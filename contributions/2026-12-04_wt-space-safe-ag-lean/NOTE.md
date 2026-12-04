# Can LLM Agents Program Model Safety? Exploring Autonomous Safety Control in Weight Space: Constructive Lean 4 Universal Constrained Safety-Edit Certification proving a weight-space edit reducing unsafe output count `hPost + dSafe = hPre` (`1 <= dSafe`) while holding utility above threshold `uFloor <= uPost` simultaneously certifies `hPost < hPre ∧ uFloor <= uPost`

- **Original Paper:** Junchi Chen, Changtao Miao, Zhenchao Jin, Yuxiao Xiang, Kaichao Jiang, Haojie Yuan, Qi Chu, Tao Gong, Nenghai Yu, [arXiv:2612.05484](https://arxiv.org/abs/2612.05484)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b2f82ead7e6fde54`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wt_space_safe_ag.py`](src/verify_wt_space_safe_ag.py), [`lean/WtSpaceSafeAg.lean`](lean/WtSpaceSafeAg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junchi Chen, Changtao Miao, Zhenchao Jin, Yuxiao Xiang, Kaichao Jiang, Haojie Yuan, Qi Chu, Tao Gong, Nenghai Yu ([arXiv:2612.05484](https://arxiv.org/abs/2612.05484), *Can LLM Agents Program Model Safety? Exploring Autonomous Safety Control in Weight Space*) study Can LLM Agents Program Model Safety? Exploring Autonomous Safety Control in Weight Space.

## Our Verified Contribution

1. **Universal Constrained Safety-Edit Certification proving a weight-space edit reducing unsafe output count `hPost + dSafe = hPre` (`1 <= dSafe`) while holding utility above threshold `uFloor <= uPost` simultaneously certifies `hPost < hPre ∧ uFloor <= uPost` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Weight-Space Autonomous Safety-Control Utility-Floor & Harm-Drop Guarantee) (Python `0/0/0`, `b2f82ead7e6fde54`):** exact-Q/integer verification.
