# A Hybrid Vision Framework for Autonomous Driving in the FIRA Urban Challenge: Constructive Lean 4 Universal Collision-Free Stopping Margin proving faster vision reaction (`dFast < dReact`) within safe obstacle clearance (`dReact + dBrake <= dClear`) strictly enlarges residual safety buffer `dClear - (dReact + dBrake) < dClear - (dFast + dBrake)`

- **Original Paper:** Walter Iran Amador Valenzuela, Bo Zhou, Meng Cheng Lau, [arXiv:2612.06035](https://arxiv.org/abs/2612.06035)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`32698462be3413f8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fira_urban_vis.py`](src/verify_fira_urban_vis.py), [`lean/FiraUrbanVis.lean`](lean/FiraUrbanVis.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Walter Iran Amador Valenzuela, Bo Zhou, Meng Cheng Lau ([arXiv:2612.06035](https://arxiv.org/abs/2612.06035), *A Hybrid Vision Framework for Autonomous Driving in the FIRA Urban Challenge*) study A Hybrid Vision Framework for Autonomous Driving in the FIRA Urban Challenge.

## Our Verified Contribution

1. **Universal Collision-Free Stopping Margin proving faster vision reaction (`dFast < dReact`) within safe obstacle clearance (`dReact + dBrake <= dClear`) strictly enlarges residual safety buffer `dClear - (dReact + dBrake) < dClear - (dFast + dBrake)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FIRA Urban Challenge Autonomous Stopping-Distance Clearance Safety) (Python `0/0/0`, `32698462be3413f8`):** exact-Q/integer verification.
