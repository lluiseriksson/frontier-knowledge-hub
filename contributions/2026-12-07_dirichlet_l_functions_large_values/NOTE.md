# Cycle #1384 — Large Values of Dirichlet $L$-Functions and Their Derivatives

- **Source:** [arXiv:2612.07569](https://arxiv.org/abs/2612.07569) (`math.NT`)
- **Authors:** Zikang Dong, Shengbo Zhao
- **Scope:** Exact cyclotomic-ring ($\mathbb{Z}[\zeta_{q-1}]/\Phi_{q-1}$, $\mathbb{Z}[\zeta_{q-1},\zeta_q]$) and `fractions.Fraction` verification across primes $q \in \{3,5,7,11,13\}$ of nonprincipal parity split $|\mathcal{X}_q^+| = (q-3)/2$, $|\mathcal{X}_q^-| = (q-1)/2$, discrete orthogonality, exact Gauss sum identities $\tau(\chi)\tau(\bar{\chi}) = \chi(-1)q$, and Theorem `thm:pointwise` projection identity `eq:projection`, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact cyclotomic / `Fraction`): [`verify_dirichlet_l_functions_large_values.py`](verify_dirichlet_l_functions_large_values.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`DirichletLFunctionsLargeValues.lean`](lean/DirichletLFunctionsLargeValues.lean)
