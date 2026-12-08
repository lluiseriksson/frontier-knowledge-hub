# Bessel Hitting-Time Tails and Critical Crossover (arXiv:2612.08067)

- **Source:** Shumpei Chiba, *Bessel hitting-time tails: all-order expansions and critical crossover* ([arXiv:2612.08067](https://arxiv.org/abs/2612.08067))
- **Python verifier:** [verify_bessel_hitting_time_crossover_tails.py](verify_bessel_hitting_time_crossover_tails.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [BesselHittingTimeCrossoverTails.lean](lean/BesselHittingTimeCrossoverTails.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. All-order tail expansions of $\mathbb{P}_a^{(\nu)}(t < \tau_{a,b}^{(\nu)} < \infty)$ with exponents $k\nu + j$ ($k \ge 1, j \ge 0$) and index reversal $T_{-\mu}(t) = c^{2\mu} T_\mu(t)$ (`eq:inversion`).
2. Rational index regrouping (`cor:rational`) for $\nu = p/q$ in lowest terms: vanishing of $q \mid k$ terms and distinctness of all regrouped exponents $rp/q + n$.
3. Exact rational bracketing of the critical crossover limit $e^{-\lambda}$ as $\nu \log t \to \lambda$ near dimension $d = 2$.
