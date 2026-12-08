# Stability for an Inverse Signorini Obstacle Problem (`arXiv:2612.11462`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of admissible ball chains, Hessian tubular bounds, and log–log stability estimates for Signorini obstacles (arXiv:2612.11462):

- Exact $\mathbb{Q}$ verification of admissible chain invariants $|x_{j+1}-x_j| \le \frac{1}{2} r_j$, $\frac{1}{2} r_j \le r_{j+1} \le 2 r_j$, and geometric packing bounds $M \le C_P \rho^{-n}$.
- Exact rational verification of detection thresholds $\mathfrak{e} \ge c \exp(-C \iota^{-P})$, tubular curvature bounds $|D^2 b_O| \le 2/r_0$, and iterated-log monotonicity.

## Files
- `verify_signorini_log_log_stability.py` — pure-stdlib zero-float Signorini chain & stability verifier.
- `lean/SignoriniLogLogStability.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
