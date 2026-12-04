# ES-Suite: A Multi-Task Benchmark and Measurement Study of Environment-Sensor Shifts: Constructive Lean 4 Universal sensing-budget monotonicity proving a lower-cost sensor configuration (`cLow < cHigh`) strictly lowers total dataset acquisition expense across `1 <= M` aligned scenes (`M * cLow < M * cHigh`)

- **Original Paper:** Eunsu Baek, Hongjun Suh, Woojin Jang, Dayeon Woo, Jinmo Yang, Reeahn Kim, [arXiv:2612.03112](https://arxiv.org/abs/2612.03112)
- **Date (UTC):** 2026-12-04T04:51:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`262f99b18a7c3110`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_essuite_sensor.py`](src/verify_essuite_sensor.py), [`lean/EssuiteSensor.lean`](lean/EssuiteSensor.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eunsu Baek, Hongjun Suh, Woojin Jang, Dayeon Woo, Jinmo Yang, Reeahn Kim ([arXiv:2612.03112](https://arxiv.org/abs/2612.03112), *ES-Suite: A Multi-Task Benchmark and Measurement Study of Environment-Sensor Shifts*) study ES-Suite: A Multi-Task Benchmark and Measurement Study of Environment-Sensor Shifts.

## Our Verified Contribution

1. **Universal sensing-budget monotonicity proving a lower-cost sensor configuration (`cLow < cHigh`) strictly lowers total dataset acquisition expense across `1 <= M` aligned scenes (`M * cLow < M * cHigh`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ES-Suite Multi-Task Sensor Acquisition-Cost Scaling Dominance) (Python `0/0/0`, `262f99b18a7c3110`):** exact-Q/integer verification.
