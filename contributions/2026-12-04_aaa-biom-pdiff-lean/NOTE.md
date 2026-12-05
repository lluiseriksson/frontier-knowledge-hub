# CFD-Derived versus Uniform Static Pressure Loading in Biomechanical Modelling of Abdominal Aortic Aneurysms: Constructive Lean 4 Universal Peak Wall-Stress Bracket proving uniform-pressure stress `sUnif` bounded by regional CFD extremes `sMin <= sUnif <= sMax` splits the stress envelope exactly as `(sUnif - sMin) + (sMax - sUnif) = sMax - sMin`.

- **Original Paper:** Mohammad Najafidoust, Benjamin Fritz Zwick, Mostafa Jamshidian, Adam Wittek, Karol Miller, [arXiv:2612.05498](https://arxiv.org/abs/2612.05498)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`728b7d32af1f1fc7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aaa_biom_pdiff.py`](src/verify_aaa_biom_pdiff.py), [`lean/AaaBiomPdiff.lean`](lean/AaaBiomPdiff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mohammad Najafidoust, Benjamin Fritz Zwick, Mostafa Jamshidian, Adam Wittek, Karol Miller ([arXiv:2612.05498](https://arxiv.org/abs/2612.05498), *CFD-Derived versus Uniform Static Pressure Loading in Biomechanical Modelling of Abdominal Aortic Aneurysms*) study CFD-Derived versus Uniform Static Pressure Loading in Biomechanical Modelling of Abdominal Aortic Aneurysms.

## Our Verified Contribution

1. **Universal Peak Wall-Stress Bracket proving uniform-pressure stress `sUnif` bounded by regional CFD extremes `sMin <= sUnif <= sMax` splits the stress envelope exactly as `(sUnif - sMin) + (sMax - sUnif) = sMax - sMin`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Biomechanical AAA Peak Wall-Stress Envelope Decomposition) (Python `0/0/0`, `728b7d32af1f1fc7`):** exact-Q/integer verification.
