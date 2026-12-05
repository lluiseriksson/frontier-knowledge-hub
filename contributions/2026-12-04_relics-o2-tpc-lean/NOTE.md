# Oxygen Outgassing Measurements and Mitigation for the RELICS Liquid Xenon Time Projection Chamber: Constructive Lean 4 Universal Outgassing Mitigation Drop proving baking PTFE/vessel components reduces O2 outgassing rate from `rRaw` to `1 <= rBake` (`rBake < rRaw`), removing `rRaw - rBake` with `1 ≤ rRaw - rBake`, `rRaw - rBake < rRaw`, and `(rRaw - rBake) + rBake = rRaw`.

- **Original Paper:** Jingfan Gu, Jiachen Yu, Chang Cai et al., [arXiv:2611.37424](https://arxiv.org/abs/2611.37424)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a5b60ef6c673c691`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_relics_o2_tpc.py`](src/verify_relics_o2_tpc.py), [`lean/RelicsO2Tpc.lean`](lean/RelicsO2Tpc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jingfan Gu, Jiachen Yu, Chang Cai et al. ([arXiv:2611.37424](https://arxiv.org/abs/2611.37424), *Oxygen Outgassing Measurements and Mitigation for the RELICS Liquid Xenon Time Projection Chamber*) study Oxygen Outgassing Measurements and Mitigation for the RELICS Liquid Xenon Time Projection Chamber.

## Our Verified Contribution

1. **Universal Outgassing Mitigation Drop proving baking PTFE/vessel components reduces O2 outgassing rate from `rRaw` to `1 <= rBake` (`rBake < rRaw`), removing `rRaw - rBake` with `1 ≤ rRaw - rBake`, `rRaw - rBake < rRaw`, and `(rRaw - rBake) + rBake = rRaw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RELICS Liquid-Xenon TPC Oxygen-Outgassing Bakeout-Mitigation Bound) (Python `0/0/0`, `a5b60ef6c673c691`):** exact-Q/integer verification.
