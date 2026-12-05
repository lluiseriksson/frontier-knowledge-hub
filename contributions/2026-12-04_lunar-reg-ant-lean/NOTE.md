# Lunar regolith effects on low-frequency antennas for Dark Ages 21-cm measurements: a self-consistent layered-medium model tested against Apollo 17 data: Constructive Lean 4 Universal Lunar-Dipole Power Partition proving total antenna power `pIn = pRad + pGnd` with regolith dielectric absorption `1 <= pGnd` strictly bounds sky-radiated power `pRad < pIn` with `pIn - pRad = pGnd`.

- **Original Paper:** Paramita Dasgupta, [arXiv:2611.38758](https://arxiv.org/abs/2611.38758)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`64583168d9ce9e70`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lunar_reg_ant.py`](src/verify_lunar_reg_ant.py), [`lean/LunarRegAnt.lean`](lean/LunarRegAnt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Paramita Dasgupta ([arXiv:2611.38758](https://arxiv.org/abs/2611.38758), *Lunar regolith effects on low-frequency antennas for Dark Ages 21-cm measurements: a self-consistent layered-medium model tested against Apollo 17 data*) study Lunar regolith effects on low-frequency antennas for Dark Ages 21-cm measurements: a self-consistent layered-medium model tested against Apollo 17 data.

## Our Verified Contribution

1. **Universal Lunar-Dipole Power Partition proving total antenna power `pIn = pRad + pGnd` with regolith dielectric absorption `1 <= pGnd` strictly bounds sky-radiated power `pRad < pIn` with `pIn - pRad = pGnd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Layered Lunar-Regolith Low-Frequency Antenna Radiation-vs-Ground-Loss Balance) (Python `0/0/0`, `64583168d9ce9e70`):** exact-Q/integer verification.
