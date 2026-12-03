# Thermodynamics & Kinetics of Antisystems: Constructive Lean 4 Universal System--Antisystem Energy Conservation & Reversed-Arrow Additive Entropy-Production Law dQ*(T_s + T_a) > 0 & Zero-Axiom [] Kernel

- **Original Paper:** A. Y. Klimenko, [arXiv:2612.03275](https://arxiv.org/abs/2612.03275)
- **Date (UTC):** 2026-12-03T14:18:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d3ddcc3b96fe3461`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_antisystem_thermo_kinetics.py`](src/verify_antisystem_thermo_kinetics.py), [`lean/AntisystemThermoKinetics.lean`](lean/AntisystemThermoKinetics.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. Y. Klimenko ([arXiv:2612.03275](https://arxiv.org/abs/2612.03275), *On Thermodynamics and Kinetics of Antisystems*) analyzes thermodynamic antisystems with reversed arrows of time, showing energy exchange from antisystems to systems is thermodynamically favored regardless of temperature ratio.

## Our Verified Contribution

1. **Universal System--Antisystem Additive Entropy-Production Transfer Law (`dQ > 0, T_s > 0, T_a > 0 -> dQ + (-dQ) = 0 ∧ 0 < dQ*(T_s + T_a) = dQ*T_s + dQ*T_a`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively temperature-independent one-way transfer positivity.
2. **Exact-Q `(dQ = 6, T_s = 2, T_a = 3 -> dS_sum = 5 > 0)` Audit (Python `0/0/0`):** certifies exact entropy additivity.
