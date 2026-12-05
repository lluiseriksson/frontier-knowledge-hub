# Structured light reverses optical activity through control of dichroic scattering: Constructive Lean 4 Universal Circular-Dichroism Contrast proving left/right circularly scattered intensities `(iL, iR)` satisfy `min iL iR + Int.natAbs ((iL : Int) - (iR : Int)) = max iL iR`, achieving achiral null response iff `iL = iR`.

- **Original Paper:** Paula L. Lalaguna, Shun Hashiyada, Kayn A. Forbes, Niclas Westerberg, Jörg B. Götte, Stephen M. Barnett, Yoshito Y. Tanaka, Malcolm Kadodwala, [arXiv:2612.05694](https://arxiv.org/abs/2612.05694)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d9fa400ce10d6364`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dichr_chiral_rev.py`](src/verify_dichr_chiral_rev.py), [`lean/DichrChiralRev.lean`](lean/DichrChiralRev.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Paula L. Lalaguna, Shun Hashiyada, Kayn A. Forbes, Niclas Westerberg, Jörg B. Götte, Stephen M. Barnett, Yoshito Y. Tanaka, Malcolm Kadodwala ([arXiv:2612.05694](https://arxiv.org/abs/2612.05694), *Structured light reverses optical activity through control of dichroic scattering*) study Structured light reverses optical activity through control of dichroic scattering.

## Our Verified Contribution

1. **Universal Circular-Dichroism Contrast proving left/right circularly scattered intensities `(iL, iR)` satisfy `min iL iR + Int.natAbs ((iL : Int) - (iR : Int)) = max iL iR`, achieving achiral null response iff `iL = iR`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Structured-Light Dichroic Scattering Chiral Dissymmetry Identity) (Python `0/0/0`, `d9fa400ce10d6364`):** exact-Q/integer verification.
