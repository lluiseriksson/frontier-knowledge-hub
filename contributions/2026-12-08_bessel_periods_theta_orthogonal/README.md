# Bessel Periods and Theta Correspondence for Orthogonal Groups (`arXiv:2612.11392`)

Pure-stdlib exact arithmetic verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of even/odd Bessel-theta lift equivalences $\varepsilon \in \{0, 1\}$, symplectic-orthogonal first-occurrence bounds $k_0 \in \{n-1, n-2\}$, and vanishing threshold $k < t - 1$ (arXiv:2612.11392):

- Exact verification of Weil-tower parity offsets $n \ge 2 - \varepsilon$, evaluation center $s = 1 - \varepsilon/2$ ($1$ vs $1/2$), first-occurrence symplectic indices, and Bessel-type vanishing regimes.

## Files
- `verify_bessel_periods_theta_orthogonal.py` — pure-stdlib zero-float Bessel-theta index verifier.
- `lean/BesselPeriodsThetaOrthogonal.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
