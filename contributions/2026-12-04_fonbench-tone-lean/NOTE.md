# FonBench: A Tone-Aware Benchmark for Fongbe Speech Recognition: Constructive Lean 4 Universal Tonal-ASR Error Decomposition proving positive tonal errors `eTone >= 1` added to segmental errors `eSeg + eTone = eTot` strictly exceed tone-blind error `eSeg < eTot`

- **Original Paper:** Fréjus A. A. Laleye, Izzoudine M. L. Yahaya, Gaëlle P. Gangbe, Imane A. Adeoti, Fabroni B. Yoclounon, Jean-Eudes D. Awanvoeke, Kevin Degila, Ferdinand Sodokin, Anziz A. Adehan, Mathieu Soglonou, Marc-André Loko, Mahuna Akplogan, [arXiv:2612.04743](https://arxiv.org/abs/2612.04743)
- **Date (UTC):** 2026-12-04T18:59:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6a72c755793d8218`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fonbench_tone.py`](src/verify_fonbench_tone.py), [`lean/FonbenchTone.lean`](lean/FonbenchTone.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fréjus A. A. Laleye, Izzoudine M. L. Yahaya, Gaëlle P. Gangbe, Imane A. Adeoti, Fabroni B. Yoclounon, Jean-Eudes D. Awanvoeke, Kevin Degila, Ferdinand Sodokin, Anziz A. Adehan, Mathieu Soglonou, Marc-André Loko, Mahuna Akplogan ([arXiv:2612.04743](https://arxiv.org/abs/2612.04743), *FonBench: A Tone-Aware Benchmark for Fongbe Speech Recognition*) study FonBench: A Tone-Aware Benchmark for Fongbe Speech Recognition.

## Our Verified Contribution

1. **Universal Tonal-ASR Error Decomposition proving positive tonal errors `eTone >= 1` added to segmental errors `eSeg + eTone = eTot` strictly exceed tone-blind error `eSeg < eTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FonBench Fongbe Speech Recognition Tone-vs-Segmental Error Conservation) (Python `0/0/0`, `6a72c755793d8218`):** exact-Q/integer verification.
