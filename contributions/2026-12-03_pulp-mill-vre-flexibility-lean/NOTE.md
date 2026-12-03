# Integrated Pulp & Paper Mill VRE Design & Flexibility: Constructive Lean 4 Universal Flexibility CAPEX-Offset Net-Savings Monotonicity, Universal Cyclic Storage Energy Balance & Zero-Axiom [] 25%-68% CAPEX-Offset Kernel

- **Original Paper:** Ariana Y. Ojeda-Paredes, Manuel Dahmen, [arXiv:2612.04172](https://arxiv.org/abs/2612.04172)
- **Date (UTC):** 2026-12-03T13:00:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cd96c0e5be09f844`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_pulp_mill_vre_flexibility.py`](src/verify_pulp_mill_vre_flexibility.py), [`lean/PulpMillVreFlexibility.lean`](lean/PulpMillVreFlexibility.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ariana Y. Ojeda-Paredes and Manuel Dahmen ([arXiv:2612.04172](https://arxiv.org/abs/2612.04172), *Optimal design and flexible operation of an integrated pulp and paper mill and its local energy supply system*) show that unit oversizing offsets 25%--68% of electricity savings across packaging paper grades.

## Our Verified Contribution

1. **Universal Flexibility CAPEX-Offset Net-Savings Monotonicity (`0 <= r1 < r2 < D, S > 0 -> 0 < (D-r2)*S < (D-r1)*S`), Universal 2-Period Cyclic Battery/Steam Storage Balance (`E2 = E0 <-> c1+c2 = d1+d2`) & Zero-Axiom `[]` `25%--68%` Offset & `(43 > 17 > 3 EUR/t)` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively net-savings monotonicity and cyclic storage conservation.
2. **CAPEX-Offset Net Savings (`32..75%`) & Cyclic Storage Trajectory (`50 -> 62 -> 50`) Audit (Python `0/0/0`):** certifies exact rational energy-system balances.
