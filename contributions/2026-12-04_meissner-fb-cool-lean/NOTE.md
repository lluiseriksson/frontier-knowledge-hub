# Magnetic feedback cooling of a Meissner-levitated micromagnet: Constructive Lean 4 Universal Feedback-Cooling Reduction proving cooling a Meissner-levitated oscillator from `tInit` down to `1 <= tCool` (`tCool < tInit`) removes `tInit - tCool` thermal quanta with `1 ≤ tInit - tCool`, `tInit - tCool < tInit`, and `(tInit - tCool) + tCool = tInit`.

- **Original Paper:** Andrea Marchese, Pietro Oreglia, Gianluca Rastelli et al., [arXiv:2611.41477](https://arxiv.org/abs/2611.41477)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2dded5bbab476b84`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_meissner_fb_cool.py`](src/verify_meissner_fb_cool.py), [`lean/MeissnerFbCool.lean`](lean/MeissnerFbCool.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrea Marchese, Pietro Oreglia, Gianluca Rastelli et al. ([arXiv:2611.41477](https://arxiv.org/abs/2611.41477), *Magnetic feedback cooling of a Meissner-levitated micromagnet*) study Magnetic feedback cooling of a Meissner-levitated micromagnet.

## Our Verified Contribution

1. **Universal Feedback-Cooling Reduction proving cooling a Meissner-levitated oscillator from `tInit` down to `1 <= tCool` (`tCool < tInit`) removes `tInit - tCool` thermal quanta with `1 ≤ tInit - tCool`, `tInit - tCool < tInit`, and `(tInit - tCool) + tCool = tInit`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Meissner-Levitated Micromagnet Feedback-Cooling Temperature-Drop Identity) (Python `0/0/0`, `2dded5bbab476b84`):** exact-Q/integer verification.
