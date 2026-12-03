# Sweep #547 — Information-Geometry Qubit Complexity: Constructive Lean 4 Scale, [0,1]-Range, Time-Reversal & Rational SO(3) Cayley Basis Invariance (`arXiv:2612.02111`)

- **Date (UTC):** 2026-12-03T01:47:29Z
- **Original author(s):** Carlo Cafaro & James Schneeloch ([arXiv:2612.02111](https://arxiv.org/abs/2612.02111))
- **Contribution:** `contributions/2026-12-03_qubit-complexity-scale-time-reversal-and-so3-cayley-invariance-lean` (#531)
- **Verification:** Python `0/0/0` (`d3f5a0cb296e5ca9`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Scale, Time-Reversal & Universal `SO(3)` Cayley Basis Invariance (Lean 4 `3/3`, `0 Classical.choice`):** proves exact `[0,1]` bounds, arbitrary-length time-reversal invariance of sum & max, and `|M(a,b,c)v|^2 = (1+a^2+b^2+c^2)^2 |v|^2`.
  - **645-Check Complexity & Rational `SO(3)` Audit (`0/0/0`):** verifies 20 scale/reversal/range checks and 625 exact rational `SO(3)` rotations.
