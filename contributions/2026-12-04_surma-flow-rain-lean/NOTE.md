# SURMA-Flow: A Deep Learning Rectified-Flow Rainfall Prior with Gauge and Satellite Guidance for 5-km Daily Analysis over Bangladesh: Constructive Lean 4 Universal Spatial Downscaling Refinement Bound proving positive fine grid spacing `dxFine >= 1` and refinement factor `fac >= 2` imply `dxFine < dxFine * fac`

- **Original Paper:** Abdullah A. Fahad, Mizanur Rahman, Torikul Islam Sanjid, Soelem Aafnan Bhuiyan, Md Jamal Uddin Khan, [arXiv:2612.00005](https://arxiv.org/abs/2612.00005)
- **Date (UTC):** 2026-12-04T12:06:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e9332c63d505f5bb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_surma_flow_rain.py`](src/verify_surma_flow_rain.py), [`lean/SurmaFlowRain.lean`](lean/SurmaFlowRain.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abdullah A. Fahad, Mizanur Rahman, Torikul Islam Sanjid, Soelem Aafnan Bhuiyan, Md Jamal Uddin Khan ([arXiv:2612.00005](https://arxiv.org/abs/2612.00005), *SURMA-Flow: A Deep Learning Rectified-Flow Rainfall Prior with Gauge and Satellite Guidance for 5-km Daily Analysis over Bangladesh*) study SURMA-Flow: A Deep Learning Rectified-Flow Rainfall Prior with Gauge and Satellite Guidance for 5-km Daily Analysis over Bangladesh.

## Our Verified Contribution

1. **Universal Spatial Downscaling Refinement Bound proving positive fine grid spacing `dxFine >= 1` and refinement factor `fac >= 2` imply `dxFine < dxFine * fac` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SURMA-Flow 5-km Rainfall Grid-Refinement Factor Bound) (Python `0/0/0`, `e9332c63d505f5bb`):** exact-Q/integer verification.
