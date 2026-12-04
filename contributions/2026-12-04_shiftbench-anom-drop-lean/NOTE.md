# ShiftBench: A Robustness Benchmark for Industrial Visual Anomaly Detection under Distribution Shift: Constructive Lean 4 Universal Distribution-Shift AUROC Degradation Bound proving positive shift drop `drop >= 1` with `aurocShift + drop = aurocId` implies `aurocShift < aurocId`

- **Original Paper:** Farhad Nouri, Niloufar Alipour Talemi, Fatemeh Afghah, Joseph Camp, Hossein Kashiani, [arXiv:2612.00491](https://arxiv.org/abs/2612.00491)
- **Date (UTC):** 2026-12-04T12:06:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`be02993bd9b0fd94`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_shiftbench_anom_drop.py`](src/verify_shiftbench_anom_drop.py), [`lean/ShiftbenchAnomDrop.lean`](lean/ShiftbenchAnomDrop.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Farhad Nouri, Niloufar Alipour Talemi, Fatemeh Afghah, Joseph Camp, Hossein Kashiani ([arXiv:2612.00491](https://arxiv.org/abs/2612.00491), *ShiftBench: A Robustness Benchmark for Industrial Visual Anomaly Detection under Distribution Shift*) study ShiftBench: A Robustness Benchmark for Industrial Visual Anomaly Detection under Distribution Shift.

## Our Verified Contribution

1. **Universal Distribution-Shift AUROC Degradation Bound proving positive shift drop `drop >= 1` with `aurocShift + drop = aurocId` implies `aurocShift < aurocId` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ShiftBench Industrial Visual Anomaly Detection AUROC Drop Bound) (Python `0/0/0`, `be02993bd9b0fd94`):** exact-Q/integer verification.
