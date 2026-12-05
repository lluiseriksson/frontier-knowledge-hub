# Sweep #5723 — How and Why to Train Your Control Barrier-Value Function: Constructive Lean 4 Universal Discrete-Time CBVF Forward Invariance proving if `0 <= h0`, decay factor `0 <= S - a`, positive scale `1 <= S`, and barrier inequality `(S - a) * h0 <= S * h1` holds in `Int`, then the next state stays safely inside the invariant set `0 <= h1` (`arXiv:2612.06244`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Manuel Hess, Matthew Kim, Dylan Hirsch, Azra Begzadic, Jorge Cortes, Soeren Hohmann, Sylvia Herbert ([arXiv:2612.06244](https://arxiv.org/abs/2612.06244))
- **Contribution:** `contributions/2026-12-04_cbvf-safety-tr-lean` (#5547)
- **Verification:** Python `0/0/0` (`50fdcd7d7bad6134`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Discrete-Time CBVF Forward Invariance proving if `0 <= h0`, decay factor `0 <= S - a`, positive scale `1 <= S`, and barrier inequality `(S - a) * h0 <= S * h1` holds in `Int`, then the next state stays safely inside the invariant set `0 <= h1` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Control Barrier-Value Function Discrete-Time Forward-Safety Invariance) (`0/0/0`):** exact arithmetic audit (`50fdcd7d7bad6134`).
