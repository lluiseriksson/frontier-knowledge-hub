# Stepwise Benchmarking on Real-World, Data-Scarce Groundwater Problems: Constructive Lean 4 Universal Darcy-flux monotonicity proving higher hydraulic conductivity (`k1 <= k2`) and steeper head drop (`dh1 <= dh2`) yield `>=` Darcy discharge (`k1 * dh1 <= k2 * dh2`)

- **Original Paper:** Julia Pelzer, Serge Kotchourko, Amin Totounferoush, Miriam Schulte, [arXiv:2612.04178](https://arxiv.org/abs/2612.04178)
- **Date (UTC):** 2026-12-04T02:34:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b7b1820bc0360aaf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_groundwater_darcy.py`](src/verify_groundwater_darcy.py), [`lean/GroundwaterDarcy.lean`](lean/GroundwaterDarcy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Julia Pelzer, Serge Kotchourko, Amin Totounferoush, Miriam Schulte ([arXiv:2612.04178](https://arxiv.org/abs/2612.04178), *Stepwise Benchmarking on Real-World, Data-Scarce Groundwater Problems*) study Stepwise Benchmarking on Real-World, Data-Scarce Groundwater Problems.

## Our Verified Contribution

1. **Universal Darcy-flux monotonicity proving higher hydraulic conductivity (`k1 <= k2`) and steeper head drop (`dh1 <= dh2`) yield `>=` Darcy discharge (`k1 * dh1 <= k2 * dh2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Groundwater Darcy Flux Permeability and Head-Gradient Monotonicity) (Python `0/0/0`, `b7b1820bc0360aaf`):** exact-Q/integer verification.
