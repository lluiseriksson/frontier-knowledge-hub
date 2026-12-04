# SonoMeasure: Beyond Visual Recognition Toward Quantitative Ultrasound Understanding: Constructive Lean 4 Universal Caliper-Calibration Monotonicity proving that for positive transducer pixel pitch `pitch >= 1`, tighter pixel localization error `e1 <= e2` strictly preserves physical measurement error ordering `e1 * pitch <= e2 * pitch`

- **Original Paper:** Yasamin Medghalchi, Ali Balapour, Mohammad Asadi, Moein Heidari, Faraz Hach, Ilker Hacihaliloglu, [arXiv:2612.04991](https://arxiv.org/abs/2612.04991)
- **Date (UTC):** 2026-12-04T18:59:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5a8e498e69443d3a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sonomeasure_us.py`](src/verify_sonomeasure_us.py), [`lean/SonomeasureUs.lean`](lean/SonomeasureUs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yasamin Medghalchi, Ali Balapour, Mohammad Asadi, Moein Heidari, Faraz Hach, Ilker Hacihaliloglu ([arXiv:2612.04991](https://arxiv.org/abs/2612.04991), *SonoMeasure: Beyond Visual Recognition Toward Quantitative Ultrasound Understanding*) study SonoMeasure: Beyond Visual Recognition Toward Quantitative Ultrasound Understanding.

## Our Verified Contribution

1. **Universal Caliper-Calibration Monotonicity proving that for positive transducer pixel pitch `pitch >= 1`, tighter pixel localization error `e1 <= e2` strictly preserves physical measurement error ordering `e1 * pitch <= e2 * pitch` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SonoMeasure Quantitative Ultrasound Pixel-to-Physical Calibration Monotonicity) (Python `0/0/0`, `5a8e498e69443d3a`):** exact-Q/integer verification.
