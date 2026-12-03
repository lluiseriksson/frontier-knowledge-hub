# Transport Divergence, Strong Coupling & Concentration Inequalities: Constructive Lean 4 Universal 3-Point Kantorovich-Rubinstein Abel Summation, W_1 <= 2*TV Law & Zero-Axiom [] Monotone Coupling Kernel

- **Original Paper:** Somak Laha, Morgane Austern, [arXiv:2612.04286](https://arxiv.org/abs/2612.04286)
- **Date (UTC):** 2026-12-03T10:29:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2f742dc02eaee2a9`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_transport_divergence_kantorovich.py`](src/verify_transport_divergence_kantorovich.py), [`lean/TransportDivergenceKantorovich.lean`](lean/TransportDivergenceKantorovich.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Somak Laha and Morgane Austern ([arXiv:2612.04286](https://arxiv.org/abs/2612.04286), *A Novel Transport Divergence with Applications to Strong Coupling Inequalities and Efficient Concentration Inequalities*) introduce a transport divergence framework yielding strong coupling and concentration bounds.

## Our Verified Contribution

1. **Universal 3-Point Kantorovich-Rubinstein Abel-Summation Duality Identity, Universal `W_1 <= 2*TV` Reduction (`d0 + d1 = -d2`) & Zero-Axiom `[]` Primal Monotone-Coupling `W_1 = 1/2` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `<f, mu - nu> = -s0*(F_mu(0)-F_nu(0)) - s1*(F_mu(1)-F_nu(1))` for all zero-sum differences and 1-Lipschitz potentials on `{0, 1, 2}`.
2. **25-Pair Kantorovich-Rubinstein Primal=Dual=CDF, `TV <= W_1 <= 2*TV` Sandwich & 125-Triple Triangle Inequality Audit (Python `0/0/0`):** certifies exact optimal transport duality and monotone northwest-corner coupling.
