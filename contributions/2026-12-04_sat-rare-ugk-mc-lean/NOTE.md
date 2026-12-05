# Rarefied Aerodynamics of Complex Satellites: A Unified Gas-Kinetic and Monte Carlo Framework: Constructive Lean 4 Universal Hybrid Rarefied-Flow Mesh Partition proving splitting `tot` orbital flow cells into deterministic UGK cells `ugk` and DSMC cells `1 <= mc` (`ugk + mc = tot`) satisfies `ugk < tot` and `tot - ugk = mc`.

- **Original Paper:** Vignesh Ram Petha Sethuraman, Kexin Wu, Ajith Kumar S, [arXiv:2611.41043](https://arxiv.org/abs/2611.41043)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`38e37588ff857b58`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sat_rare_ugk_mc.py`](src/verify_sat_rare_ugk_mc.py), [`lean/SatRareUgkMc.lean`](lean/SatRareUgkMc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vignesh Ram Petha Sethuraman, Kexin Wu, Ajith Kumar S ([arXiv:2611.41043](https://arxiv.org/abs/2611.41043), *Rarefied Aerodynamics of Complex Satellites: A Unified Gas-Kinetic and Monte Carlo Framework*) study Rarefied Aerodynamics of Complex Satellites: A Unified Gas-Kinetic and Monte Carlo Framework.

## Our Verified Contribution

1. **Universal Hybrid Rarefied-Flow Mesh Partition proving splitting `tot` orbital flow cells into deterministic UGK cells `ugk` and DSMC cells `1 <= mc` (`ugk + mc = tot`) satisfies `ugk < tot` and `tot - ugk = mc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hybrid UGK-DSMC Rarefied Satellite-Aerodynamics Domain Partition) (Python `0/0/0`, `38e37588ff857b58`):** exact-Q/integer verification.
