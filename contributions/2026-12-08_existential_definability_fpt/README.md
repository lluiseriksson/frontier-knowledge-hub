# Existential Definability in F_p(t) (`arXiv:2612.11560`)

Pure-stdlib characteristic-$p$ polynomial verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of uniform existential definability of $\mathbb{F}_q[u]$ in $\mathbb{F}_q(t)$ (arXiv:2612.11560):

- Exact verification of Frobenius linearization $(1+t)^{p^d} = 1 + t^{p^d}$, ultrametric depth $\delta(x+y) \ge \min(\delta(x), \delta(y))$, and height scaling $h(f) = p^d \deg(f_0)$.
- Riemann–Hurwitz unramified fiber lower bound $(|Y| - 4)d + 4 \ge 4$ for separable rational maps and $Q = p^s \ge 25$ pole predicates.

## Files
- `verify_existential_definability_fpt.py` — pure-stdlib exact $\mathbb{F}_p[t]$ & Riemann–Hurwitz verifier.
- `lean/ExistentialDefinabilityFpt.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
