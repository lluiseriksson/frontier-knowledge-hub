# Benchmarking Deep and Foundation Models for Agricultural Crop Price Forecasting and Market Interventions: Constructive Lean 4 Universal Price-Stabilization Band Soundness proving clamping raw crop price `pRaw` between minimum support price `pFloor` and retail ceiling `pCeil` (`pFloor <= pCeil`) satisfies `pFloor <= min pCeil (max pFloor pRaw) ∧ min pCeil (max pFloor pRaw) <= pCeil`

- **Original Paper:** Geetha Charan, Kodur Sai Vinay Sathvik, Manojkumar Patil, V. Priyanka, Rohit P Suresh, Samip Poudel, Piyush Kumar, P Gayathri, Mayank Ratan Bhardwaj, Y. Narahari, [arXiv:2612.05503](https://arxiv.org/abs/2612.05503)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`06f351a4d0520bb9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_crop_price_bench.py`](src/verify_crop_price_bench.py), [`lean/CropPriceBench.lean`](lean/CropPriceBench.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Geetha Charan, Kodur Sai Vinay Sathvik, Manojkumar Patil, V. Priyanka, Rohit P Suresh, Samip Poudel, Piyush Kumar, P Gayathri, Mayank Ratan Bhardwaj, Y. Narahari ([arXiv:2612.05503](https://arxiv.org/abs/2612.05503), *Benchmarking Deep and Foundation Models for Agricultural Crop Price Forecasting and Market Interventions*) study Benchmarking Deep and Foundation Models for Agricultural Crop Price Forecasting and Market Interventions.

## Our Verified Contribution

1. **Universal Price-Stabilization Band Soundness proving clamping raw crop price `pRaw` between minimum support price `pFloor` and retail ceiling `pCeil` (`pFloor <= pCeil`) satisfies `pFloor <= min pCeil (max pFloor pRaw) ∧ min pCeil (max pFloor pRaw) <= pCeil` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Agricultural Crop-Price Market-Intervention Floor-Ceiling Band Clamping) (Python `0/0/0`, `06f351a4d0520bb9`):** exact-Q/integer verification.
