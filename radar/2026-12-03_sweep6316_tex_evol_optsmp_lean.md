# Sweep #6316 — Efficient Simulation of Texture Evolution using Optimal Sampling: Constructive Lean 4 Universal Optimal-Sampling Work Reduction proving compact optimal orientation set `nOpt < nMC` integrated over `1 <= nStep` strain increments strictly slashes total crystal-plasticity evaluations `nStep * nOpt < nStep * nMC` by exact savings `nStep * (nMC - nOpt)`. (`arXiv:2612.06075`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Ralf Hielscher, Erik Wünsche ([arXiv:2612.06075](https://arxiv.org/abs/2612.06075))
- **Contribution:** `contributions/2026-12-04_tex-evol-optsmp-lean` (#6103)
- **Verification:** Python `0/0/0` (`6898565b477bdbec`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Optimal-Sampling Work Reduction proving compact optimal orientation set `nOpt < nMC` integrated over `1 <= nStep` strain increments strictly slashes total crystal-plasticity evaluations `nStep * nOpt < nStep * nMC` by exact savings `nStep * (nMC - nOpt)`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Crystallographic Texture-Evolution Optimal Orientation-Sampling Speedup) (`0/0/0`):** exact arithmetic audit (`6898565b477bdbec`).
