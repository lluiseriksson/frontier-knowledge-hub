# Generalized Hermite-Birkhoff Interpolation via SWIMLS (arXiv:2612.08061)

- **Source:** arXiv:2612.08061 (*Generalized Hermite-Birkhoff interpolation of arbitrary order in any dimension via singular-weight moving least squares*)
- **Python verifier:** [verify_swimls_hermite_birkhoff_interpolation.py](verify_swimls_hermite_birkhoff_interpolation.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [SwimlsHermiteBirkhoffInterpolation.lean](lean/SwimlsHermiteBirkhoffInterpolation.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Exact Fischer inner-product adjointness (`lem:fischer`): $\langle q, |z|^{2\ell} p \rangle = \langle \Delta^\ell q, p \rangle$, yielding the orthogonal decomposition $\Pi_\mu = \ker(\Delta^\ell|_{\Pi_\mu}) \oplus |z|^{2\ell}\Pi_{\mu - 2\ell}$ (`rem:decomposition`).
2. Monomial polyharmonic criterion (`lem:harmonic-monomial`): $\Delta^\ell \xi^\beta = 0 \iff \sum_j \lfloor \beta_j / 2 \rfloor < \ell$.
3. Exact error representation (`thm:error`, `cor:exact`) and sharp Komargodski-Levin threshold: all Hermite data of order $k$ are reproduced iff even $\alpha > k$ (strictly beating $2k$ for all $k \ge 3$).
