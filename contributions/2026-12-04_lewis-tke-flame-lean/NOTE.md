# Experimental investigation of the turbulent kinetic energy budget in small Lewis number premixed flames: Constructive Lean 4 Universal Flame TKE-Budget Balance proving total turbulent-kinetic-energy production `prod = diss + trans` balanced by viscous dissipation `diss` and transport/pressure-dilatation `1 <= trans` satisfies `diss < prod` and `prod - diss = trans`.

- **Original Paper:** Ali Rostami, Sina Kheirkhah, [arXiv:2611.38412](https://arxiv.org/abs/2611.38412)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6389ca5e55e9dd3d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lewis_tke_flame.py`](src/verify_lewis_tke_flame.py), [`lean/LewisTkeFlame.lean`](lean/LewisTkeFlame.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ali Rostami, Sina Kheirkhah ([arXiv:2611.38412](https://arxiv.org/abs/2611.38412), *Experimental investigation of the turbulent kinetic energy budget in small Lewis number premixed flames*) study Experimental investigation of the turbulent kinetic energy budget in small Lewis number premixed flames.

## Our Verified Contribution

1. **Universal Flame TKE-Budget Balance proving total turbulent-kinetic-energy production `prod = diss + trans` balanced by viscous dissipation `diss` and transport/pressure-dilatation `1 <= trans` satisfies `diss < prod` and `prod - diss = trans`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Small-Lewis-Number Premixed-Flame Turbulent-Kinetic-Energy Budget Identity) (Python `0/0/0`, `6389ca5e55e9dd3d`):** exact-Q/integer verification.
