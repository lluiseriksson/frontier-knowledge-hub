# Sweep #4710 — Regularized Dirichlet Traces: Stability of the Ball & Boundary Corrections (`arXiv:2612.05982`, Cycle #336)

- **Date:** 2026-12-04
- **Author & Paper:** David Kalaj, *Regularized Dirichlet traces: stability of the ball and boundary corrections*, `arXiv:2612.05982` (`math.FA`)
- **Contribution:** [#4608 — `contributions/2026-12-04_regularized_dirichlet_traces/NOTE.md`](../contributions/2026-12-04_regularized_dirichlet_traces/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4735` | **Lemma ID:** `LEM-2026-12-04-333315696`
- **Verification:** **CLEAN PASS** — pure-stdlib `Fraction` jet/Weyl verifier `OVERALL: ALL PASS` (SHA-256 `2c557365698a5435213c9fef54675ffb2cc72fe7d571212f4f3bcf129fb18d49`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Weyl Constants & Planar Sharp `1/6` Hessian Deficit (`thm:critical`, `thm:hessian`, `T1`–`T5`, `T19`):** Verified exact `c_d / p = omega_d / (2*pi)^d` across `d = 2..14`, Dostanic planar matching, and harmonic expansion `1/2 * (H_{n+1} - 3/2)` yielding `1/6` at `n=2` and strict positivity for `n>=3` (`T4`).
2. **3D Riesz-2 Cutoff & Unit Ball Trace (`cor:three`, `T7`–`T10`):** Verified Frank–Geisinger `L_2 = 1/(8*pi)`, `L_3 = 1/(15*pi^2)`, Mellin Beta expansion `B(s,3) = 1/s - 3/2 + 7s/4 - 15s^2/8`, Riesz shift `+3S/(32*pi)`, and 3D unit ball `1 - log 2 - gamma/2` (`11/8 - log 2 - gamma/2`).
3. **4D Boundary Curvature Moment & Unit Ball (`cor:four`, `T11`–`T15`):** Verified jet `M(0) = 1/3`, `M'(0) = -gamma/6 - 1/36` yielding `(2*gamma/3 + 1/18)/(16*pi^2) * int H`, and 4D ball `3/16 + 1/48 + (gamma - log 2)/4 = 5/24 + (gamma - log 2)/4`.
