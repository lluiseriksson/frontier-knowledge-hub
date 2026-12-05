# Excitation of non-radiating modes in an infinite chain of emitters through the effect of radiation friction: Constructive Lean 4 Universal Brillouin-Zone Light-Cone Partition proving splitting `tot` chain wavevectors into inside-light-cone radiative modes `rad` and outside-light-cone dark modes `1 <= dark` (`rad + dark = tot`) satisfies `rad < tot` and `tot - rad = dark`.

- **Original Paper:** N. V. Makarenko, E. E. Peganov, S. V. Popruzhenko, [arXiv:2611.37371](https://arxiv.org/abs/2611.37371)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fee9385ccd4fd67f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nonrad_radfric.py`](src/verify_nonrad_radfric.py), [`lean/NonradRadfric.lean`](lean/NonradRadfric.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

N. V. Makarenko, E. E. Peganov, S. V. Popruzhenko ([arXiv:2611.37371](https://arxiv.org/abs/2611.37371), *Excitation of non-radiating modes in an infinite chain of emitters through the effect of radiation friction*) study Excitation of non-radiating modes in an infinite chain of emitters through the effect of radiation friction.

## Our Verified Contribution

1. **Universal Brillouin-Zone Light-Cone Partition proving splitting `tot` chain wavevectors into inside-light-cone radiative modes `rad` and outside-light-cone dark modes `1 <= dark` (`rad + dark = tot`) satisfies `rad < tot` and `tot - rad = dark`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Emitter-Chain Light-Cone Bright vs Subradiant Non-Radiating Mode Partition) (Python `0/0/0`, `fee9385ccd4fd67f`):** exact-Q/integer verification.
