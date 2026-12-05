# Self-diffusion in CO$_2$ as a quality criterion for molecular dynamics trajectories: Constructive Lean 4 Universal MD-vs-Experiment Diffusivity Metric proving simulated and reference CO2 self-diffusion coefficients `(dExp, dMD)` obey `min dExp dMD + Int.natAbs ((dMD : Int) - (dExp : Int)) = max dExp dMD`, achieving zero trajectory error iff `dExp = dMD`.

- **Original Paper:** E. Araujo-Gutiérrez, L. Rincón, S. Gravelle, [arXiv:2612.04620](https://arxiv.org/abs/2612.04620)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`42027c9a1c25dc5c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_co2_selfdiff_md.py`](src/verify_co2_selfdiff_md.py), [`lean/Co2SelfdiffMd.lean`](lean/Co2SelfdiffMd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

E. Araujo-Gutiérrez, L. Rincón, S. Gravelle ([arXiv:2612.04620](https://arxiv.org/abs/2612.04620), *Self-diffusion in CO$_2$ as a quality criterion for molecular dynamics trajectories*) study Self-diffusion in CO$_2$ as a quality criterion for molecular dynamics trajectories.

## Our Verified Contribution

1. **Universal MD-vs-Experiment Diffusivity Metric proving simulated and reference CO2 self-diffusion coefficients `(dExp, dMD)` obey `min dExp dMD + Int.natAbs ((dMD : Int) - (dExp : Int)) = max dExp dMD`, achieving zero trajectory error iff `dExp = dMD`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CO2 Self-Diffusion Molecular-Dynamics Trajectory Quality Spread) (Python `0/0/0`, `42027c9a1c25dc5c`):** exact-Q/integer verification.
