# Revisiting and comparing the Carnot Cycle and the Otto Cycle: Constructive Lean 4 Universal thermodynamic ceiling proving for any hot/cold reservoirs `tC < tH` and scaled Otto efficiency `etaO <= etaC`, the Carnot ceiling dominates with nonnegative irreversibility gap `etaO + (etaC - etaO) = etaC` and positive work span `1 <= tH - tC`

- **Original Paper:** Tiago Kroetz, [arXiv:2612.01771](https://arxiv.org/abs/2612.01771)
- **Date (UTC):** 2026-12-04T07:17:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e8a945b5c11c6aaa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_carnot_otto_cyc.py`](src/verify_carnot_otto_cyc.py), [`lean/CarnotOttoCyc.lean`](lean/CarnotOttoCyc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tiago Kroetz ([arXiv:2612.01771](https://arxiv.org/abs/2612.01771), *Revisiting and comparing the Carnot Cycle and the Otto Cycle*) study Revisiting and comparing the Carnot Cycle and the Otto Cycle.

## Our Verified Contribution

1. **Universal thermodynamic ceiling proving for any hot/cold reservoirs `tC < tH` and scaled Otto efficiency `etaO <= etaC`, the Carnot ceiling dominates with nonnegative irreversibility gap `etaO + (etaC - etaO) = etaC` and positive work span `1 <= tH - tC` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Carnot-Over-Otto Thermodynamic Efficiency Ceiling & Reservoir Gap Conservation) (Python `0/0/0`, `e8a945b5c11c6aaa`):** exact-Q/integer verification.
