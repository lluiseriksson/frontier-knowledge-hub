# Sweep #409 — Simplified Equivalence of LP and Zero-Sum Games: Constructive Lean 4 Formalization of Dantzig Resolution, von Stengel Value Bijection & Zero-Value Game G_M (`arXiv:2612.00930`)

- **Date (UTC):** 2026-12-02T19:50:51Z
- **Original author(s):** Ilan Adler & Bernhard von Stengel ([arXiv:2612.00930](https://arxiv.org/abs/2612.00930))
- **Contribution:** `contributions/2026-12-02_simplified-lp-zero-sum-games-dantzig-and-von-stengel-bijection-lean` (#392)
- **Verification:** Python `0/0/0` (`68d01e6f43a58636`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Constructive Lean 4 Proofs (`4/4`, `0 Classical.choice`):** proves strong duality `b^T y = c^T x` & Farkas dichotomy (`thm:dantzig-resolution`), mutual exclusivity, strict monotonicity & inverse of `v* = w*/(M+1+w*)` (`thm:vScorrect`), and zero-value game `G_M` normalization (`thm:zero-game`).
  - **Exact Pure-`Q` LP/Game Audit:** verifies all 3 LP resolution regimes (optimal pair, primal infeasible, dual infeasible) and `20` exact rational `v* <-> w*` checks.
