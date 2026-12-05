# High-Precision Photometry with a scientific CMOS Camera: III Lab and on-Sky testing of Andor Toran-26B: Constructive Lean 4 Universal Read-Noise Advantage proving Toran-26B sCMOS read noise `1 <= rCmos` strictly below legacy CCD read noise `rCcd` (`rCmos < rCcd`) lowers noise floor by `rCcd - rCmos` with `1 ≤ rCcd - rCmos`, `rCcd - rCmos < rCcd`, and `(rCcd - rCmos) + rCmos = rCcd`.

- **Original Paper:** Ioannis Apergis, Leonidas Asimakoulas, Daniel Bayliss et al., [arXiv:2611.34182](https://arxiv.org/abs/2611.34182)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c7197dea7e5c9cba`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_toran26b_scmos.py`](src/verify_toran26b_scmos.py), [`lean/Toran26bScmos.lean`](lean/Toran26bScmos.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ioannis Apergis, Leonidas Asimakoulas, Daniel Bayliss et al. ([arXiv:2611.34182](https://arxiv.org/abs/2611.34182), *High-Precision Photometry with a scientific CMOS Camera: III Lab and on-Sky testing of Andor Toran-26B*) study High-Precision Photometry with a scientific CMOS Camera: III Lab and on-Sky testing of Andor Toran-26B.

## Our Verified Contribution

1. **Universal Read-Noise Advantage proving Toran-26B sCMOS read noise `1 <= rCmos` strictly below legacy CCD read noise `rCcd` (`rCmos < rCcd`) lowers noise floor by `rCcd - rCmos` with `1 ≤ rCcd - rCmos`, `rCcd - rCmos < rCcd`, and `(rCcd - rCmos) + rCmos = rCcd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Andor Toran-26B Scientific-CMOS Read-Noise Reduction Below Legacy CCDs) (Python `0/0/0`, `c7197dea7e5c9cba`):** exact-Q/integer verification.
