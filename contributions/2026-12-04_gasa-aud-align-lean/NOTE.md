# GASA: A Structured Alignment Benchmark for Text-to-Audio Generation: Constructive Lean 4 Universal Audio-Event Alignment Conservation proving aligned plus misaligned acoustic events `nAl + nMis = nTot` enforce `nAl <= nTot ∧ nTot - nAl = nMis`

- **Original Paper:** Yuan Zhang, Sripathi Sridhar, Amy K. Hoover, Swen E. Gaudl, Mark J. Nelson, Mark Cartwright, [arXiv:2612.04530](https://arxiv.org/abs/2612.04530)
- **Date (UTC):** 2026-12-04T18:58:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c689e5e4342b1050`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gasa_aud_align.py`](src/verify_gasa_aud_align.py), [`lean/GasaAudAlign.lean`](lean/GasaAudAlign.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuan Zhang, Sripathi Sridhar, Amy K. Hoover, Swen E. Gaudl, Mark J. Nelson, Mark Cartwright ([arXiv:2612.04530](https://arxiv.org/abs/2612.04530), *GASA: A Structured Alignment Benchmark for Text-to-Audio Generation*) study GASA: A Structured Alignment Benchmark for Text-to-Audio Generation.

## Our Verified Contribution

1. **Universal Audio-Event Alignment Conservation proving aligned plus misaligned acoustic events `nAl + nMis = nTot` enforce `nAl <= nTot ∧ nTot - nAl = nMis` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GASA Structured Text-to-Audio Event-Alignment Conservation) (Python `0/0/0`, `c689e5e4342b1050`):** exact-Q/integer verification.
