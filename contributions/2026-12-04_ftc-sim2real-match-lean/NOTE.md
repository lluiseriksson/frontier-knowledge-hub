# From Sim to Real and Back: A Physics Simulator for FIRST Tech Challenge: Constructive Lean 4 Universal FTC-match scoring identity proving autonomous `a`, teleop `t`, and endgame `e` points sum identically under any scoring grouping (`(a + t) + e = a + (t + e)`)

- **Original Paper:** Lening Li, Na Li, [arXiv:2612.00691](https://arxiv.org/abs/2612.00691)
- **Date (UTC):** 2026-12-04T12:05:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6d514bb8618ad4b8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ftc_sim2real_match.py`](src/verify_ftc_sim2real_match.py), [`lean/FtcSim2realMatch.lean`](lean/FtcSim2realMatch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lening Li, Na Li ([arXiv:2612.00691](https://arxiv.org/abs/2612.00691), *From Sim to Real and Back: A Physics Simulator for FIRST Tech Challenge*) study From Sim to Real and Back: A Physics Simulator for FIRST Tech Challenge.

## Our Verified Contribution

1. **Universal FTC-match scoring identity proving autonomous `a`, teleop `t`, and endgame `e` points sum identically under any scoring grouping (`(a + t) + e = a + (t + e)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FIRST Tech Challenge Three-Phase Match-Score Associativity) (Python `0/0/0`, `6d514bb8618ad4b8`):** exact-Q/integer verification.
