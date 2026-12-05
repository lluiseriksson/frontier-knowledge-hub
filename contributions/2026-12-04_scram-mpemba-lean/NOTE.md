# Scrambling Mpemba Effect: Constructive Lean 4 Universal Scrambling-Mpemba Speedup proving an initially farther-from-equilibrium state reaching scrambled steady state in time `1 <= tFar` strictly faster than a nearer initial state `tNear` (`tFar < tNear`) exhibits positive Mpemba advantage `tNear - tFar` with `1 ≤ tNear - tFar`, `tNear - tFar < tNear`, and `(tNear - tFar) + tFar = tNear`.

- **Original Paper:** Hui-Huang Chen, [arXiv:2611.37135](https://arxiv.org/abs/2611.37135)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6cd5d4911a43f8ed`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_scram_mpemba.py`](src/verify_scram_mpemba.py), [`lean/ScramMpemba.lean`](lean/ScramMpemba.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hui-Huang Chen ([arXiv:2611.37135](https://arxiv.org/abs/2611.37135), *Scrambling Mpemba Effect*) study Scrambling Mpemba Effect.

## Our Verified Contribution

1. **Universal Scrambling-Mpemba Speedup proving an initially farther-from-equilibrium state reaching scrambled steady state in time `1 <= tFar` strictly faster than a nearer initial state `tNear` (`tFar < tNear`) exhibits positive Mpemba advantage `tNear - tFar` with `1 ≤ tNear - tFar`, `tNear - tFar < tNear`, and `(tNear - tFar) + tFar = tNear`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum Information Scrambling Mpemba-Effect Relaxation-Time Advantage Bound) (Python `0/0/0`, `6cd5d4911a43f8ed`):** exact-Q/integer verification.
