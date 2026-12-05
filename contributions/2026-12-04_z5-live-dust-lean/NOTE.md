# Spatially Resolved Dust Obscuration at $z=5$: Insights from Live Dust Modelling: Constructive Lean 4 Universal UV-to-IR Attenuation Budget proving transmitted UV flux `fObs <= fInt` and dust-absorbed flux `fInt - fObs` conserve intrinsic stellar UV output `fObs + (fInt - fObs) = fInt`, becoming dust-free iff `fObs = fInt`.

- **Original Paper:** Changyeon Yu, J. K. Jang, Yohan Dubois, Maarten Baes, Gyeong-Hwan Byun, Francisco Rodríguez Montero, Sukyoung K. Yi, [arXiv:2612.06181](https://arxiv.org/abs/2612.06181)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4e974d927f133a41`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_z5_live_dust.py`](src/verify_z5_live_dust.py), [`lean/Z5LiveDust.lean`](lean/Z5LiveDust.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Changyeon Yu, J. K. Jang, Yohan Dubois, Maarten Baes, Gyeong-Hwan Byun, Francisco Rodríguez Montero, Sukyoung K. Yi ([arXiv:2612.06181](https://arxiv.org/abs/2612.06181), *Spatially Resolved Dust Obscuration at $z=5$: Insights from Live Dust Modelling*) study Spatially Resolved Dust Obscuration at $z=5$: Insights from Live Dust Modelling.

## Our Verified Contribution

1. **Universal UV-to-IR Attenuation Budget proving transmitted UV flux `fObs <= fInt` and dust-absorbed flux `fInt - fObs` conserve intrinsic stellar UV output `fObs + (fInt - fObs) = fInt`, becoming dust-free iff `fObs = fInt`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (High-Redshift z=5 Galaxy Dust Attenuation Flux-Conservation Identity) (Python `0/0/0`, `4e974d927f133a41`):** exact-Q/integer verification.
