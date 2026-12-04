# Disturbance Attenuation in Output-Feedback Binary Model Reference Adaptive Control of Arbitrary Relative Degree: Constructive Lean 4 Universal adaptive disturbance-rejection identity proving strictly attenuated residual error (`dOut < dIn`) guarantees positive attenuation margin (`1 <= dIn - dOut`) and exact decomposition `dOut + (dIn - dOut) = dIn`

- **Original Paper:** Victor Hugo Pereira Rodrigues, Tiago Roux Oliveira, [arXiv:2612.00630](https://arxiv.org/abs/2612.00630)
- **Date (UTC):** 2026-12-04T07:17:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8dc9d2985c27475b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_binary_mrac_atten.py`](src/verify_binary_mrac_atten.py), [`lean/BinaryMracAtten.lean`](lean/BinaryMracAtten.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Victor Hugo Pereira Rodrigues, Tiago Roux Oliveira ([arXiv:2612.00630](https://arxiv.org/abs/2612.00630), *Disturbance Attenuation in Output-Feedback Binary Model Reference Adaptive Control of Arbitrary Relative Degree*) study Disturbance Attenuation in Output-Feedback Binary Model Reference Adaptive Control of Arbitrary Relative Degree.

## Our Verified Contribution

1. **Universal adaptive disturbance-rejection identity proving strictly attenuated residual error (`dOut < dIn`) guarantees positive attenuation margin (`1 <= dIn - dOut`) and exact decomposition `dOut + (dIn - dOut) = dIn` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Binary MRAC Output-Feedback Disturbance-Attenuation Margin Law) (Python `0/0/0`, `8dc9d2985c27475b`):** exact-Q/integer verification.
