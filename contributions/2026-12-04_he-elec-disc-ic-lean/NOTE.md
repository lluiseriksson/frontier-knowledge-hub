# High-energy Electron Transport with Discrete Inverse Compton Scatterings: Constructive Lean 4 Universal Discrete-IC Conservation proving initial relativistic electron energy `eInit` partitioned into upscattered gamma-ray photon `eRad` and post-scattering residual electron `1 <= eRem` (`eRad + eRem = eInit`) satisfies `eRad < eInit` and `eInit - eRad = eRem`.

- **Original Paper:** Ruihao Jing, Siming Liu, [arXiv:2611.34320](https://arxiv.org/abs/2611.34320)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`52ea155ccfd990e6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_he_elec_disc_ic.py`](src/verify_he_elec_disc_ic.py), [`lean/HeElecDiscIc.lean`](lean/HeElecDiscIc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruihao Jing, Siming Liu ([arXiv:2611.34320](https://arxiv.org/abs/2611.34320), *High-energy Electron Transport with Discrete Inverse Compton Scatterings*) study High-energy Electron Transport with Discrete Inverse Compton Scatterings.

## Our Verified Contribution

1. **Universal Discrete-IC Conservation proving initial relativistic electron energy `eInit` partitioned into upscattered gamma-ray photon `eRad` and post-scattering residual electron `1 <= eRem` (`eRad + eRem = eInit`) satisfies `eRad < eInit` and `eInit - eRad = eRem`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Klein-Nishina Discrete Inverse-Compton Electron Energy-Transfer Conservation) (Python `0/0/0`, `52ea155ccfd990e6`):** exact-Q/integer verification.
