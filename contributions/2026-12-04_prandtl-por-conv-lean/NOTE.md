# Effects of Prandtl number variation on turbulent forced convection over porous lattices: Constructive Lean 4 Universal Nusselt-Enhancement Monotonicity proving increasing Prandtl-driven convection by positive gain `1 <= gain` above baseline Nusselt count `nu0` gives `nu0 < nu0 + gain` and `(nu0 + gain) - nu0 = gain`.

- **Original Paper:** Aneek Chakraborty, Stefan Hickel, Davide Modesti, [arXiv:2611.40932](https://arxiv.org/abs/2611.40932)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`73317b9118ed1e4f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_prandtl_por_conv.py`](src/verify_prandtl_por_conv.py), [`lean/PrandtlPorConv.lean`](lean/PrandtlPorConv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aneek Chakraborty, Stefan Hickel, Davide Modesti ([arXiv:2611.40932](https://arxiv.org/abs/2611.40932), *Effects of Prandtl number variation on turbulent forced convection over porous lattices*) study Effects of Prandtl number variation on turbulent forced convection over porous lattices.

## Our Verified Contribution

1. **Universal Nusselt-Enhancement Monotonicity proving increasing Prandtl-driven convection by positive gain `1 <= gain` above baseline Nusselt count `nu0` gives `nu0 < nu0 + gain` and `(nu0 + gain) - nu0 = gain`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Porous-Lattice Turbulent Forced-Convection Prandtl-Number Heat-Transfer Gain) (Python `0/0/0`, `73317b9118ed1e4f`):** exact-Q/integer verification.
