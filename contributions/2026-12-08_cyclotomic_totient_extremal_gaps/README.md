# Totient Bound & Extremal Gaps in Cyclotomic Polynomials (`arXiv:2611.22795`)

**Paper:** *The totient bound and extremal gaps in cyclotomic polynomials* (Qi-Yang Zheng, arXiv:2611.22795).

## Verified Mathematical Content

1. **Resolution of Conjectures of Ambrosino-Hong-Lee (Conj. 7) & Zhang (Conj. 0.1) (`thm:main`):** Exact $\mathbb{Z}[x]$ construction of $\Phi_{mp}(x) = \Phi_m(x^p)/\Phi_m(x)$ verifying $p < m \implies g(\Phi_{mp}) < \varphi(m)$ and $p > m \implies g(\Phi_{mp}) = \varphi(m)$ occurring $2\lfloor p/m\rfloor$ times at $(jm-d, jm)$ and $(D-jm, D-jm+d)$ with endpoint coefficients $(-1,+1)$ and $(+1,-1)$.
2. **Repeated Factors, Partial Truncations & Cyclic Zero Runs (`cor:odd-radical`, `prop:trunc`, `prop:block`, `prop:even-block`):** Exact $\mathbb{Z}[x]$ checks of radical reduction $\Phi_n(x)=\Phi_R(x^{n/R})$, truncation equation $\Phi_m(x)A(x) = P_i(x^p) + cx^b$, and cyclic runs of $d-1$ zeros in $G_i \bmod x^m - 1$.

## Verification Artifacts

- `verify_cyclotomic_totient_extremal_gaps.py` — Pure-stdlib exact $\mathbb{Z}[x]$ verifier (`python -W error`).
- `lean/CyclotomicTotientExtremalGaps.lean` — 20 constructive `Init`-only Lean 4.36.0 theorems (`ALL_ZERO_BAD` axioms).
