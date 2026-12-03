# When Does Better Beam Management Pay Off? Bottlenecks and Sizing for URLLC in 6G mmWave Cells: Constructive Lean 4 Universal URLLC beam-alignment deadline-slack theorem (`ta1 < ta2`, `ta2 + Ttx ≤ D`)

- **Original Paper:** Sneihil Gopal, Webert Montlouis, [arXiv:2612.00976](https://arxiv.org/abs/2612.00976)
- **Date (UTC):** 2026-12-03T22:41:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2a4ca00a4b82ee3f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_urllc_6g_beam.py`](src/verify_urllc_6g_beam.py), [`lean/Urllc6gBeam.lean`](lean/Urllc6gBeam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sneihil Gopal, Webert Montlouis ([arXiv:2612.00976](https://arxiv.org/abs/2612.00976), *When Does Better Beam Management Pay Off? Bottlenecks and Sizing for URLLC in 6G mmWave Cells*) study When Does Better Beam Management Pay Off? Bottlenecks and Sizing for URLLC in 6G mmWave Cells.

## Our Verified Contribution

1. **Universal URLLC beam-alignment deadline-slack theorem (`ta1 < ta2`, `ta2 + Ttx ≤ D`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (6G mmWave `URLLC` Beam Management: Faster-Tracking Deadline-Slack Law) (Python `0/0/0`, `2a4ca00a4b82ee3f`):** exact-Q/integer verification.
