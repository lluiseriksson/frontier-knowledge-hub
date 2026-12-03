# Polyharmonic Yamabe Delaunay Solutions: Constructive Lean 4 GJMS Cylindrical Symbol Self-Adjoint Pairing, Critical Scaling & Linearized Bifurcation

- **Original Paper:** Tobias Koenig, [arXiv:2612.02331](https://arxiv.org/abs/2612.02331)
- **Date (UTC):** 2026-12-03T02:44:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dee06770cf7fb273`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_polyharmonic_yamabe_delaunay.py`](src/verify_polyharmonic_yamabe_delaunay.py), [`lean/PolyharmonicYamabeDelaunay.lean`](lean/PolyharmonicYamabeDelaunay.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tobias Koenig ([arXiv:2612.02331](https://arxiv.org/abs/2612.02331), *Classification and non-degeneracy of Delaunay-type solutions to the polyharmonic Yamabe equation*) classifies all positive singular Delaunay-type solutions `u_{eps,tau}(x) = |x|^{-(n-2k)/2} v_eps(ln|x| + tau)` of `(-Delta)^k u = u^{(n+2k)/(n-2k)}` for `1 <= k < n/2` and proves their linearized non-degeneracy.

## Our Verified Contribution

1. **Polyharmonic Yamabe Critical Scaling, GJMS Self-Adjoint Pairing & Linearized Morse Instability (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively for ALL `1 <= k < n/2`: (a) exact Emden-Fowler scaling balance `(n-2k)(n+2k) = (n-2k)^2 + 4k(n-2k)` and strict decrease of `p_{n,k} = (n+2k)/(n-2k)` in `n`; (b) exact algebraic pairing of the `j`-th and `(k-1-j)`-th spherical-Laplacian shifts canceling all odd-order drift terms to yield the self-adjoint GJMS symbol `P_{n,k}(i*omega) = prod_{m=0}^{k-1} (omega^2 + ((n-2k+4m)/2)^2)`; (c) exact `k=1` Schoen-Delaunay linearized bifurcation factorization vanishing iff `omega^2 = n - 2`; and (d) strict positivity and strict `omega^2`-monotonicity of the cleared GJMS symbol `Q_{n,k}(omega^2)` with strictly negative zero-mode linearization `(n-2k)Q(0) < (n+2k)Q(0)`.
2. **Exact Symbolic GJMS Factorization & Bifurcation Audit (Python `0/0/0`):** Verifies symbolic polynomial equality between the direct iterated spherical-Laplacian product and the paired GJMS product across `72` `(n,k)` pairs (`1 <= k <= 6`), `112` scaling pairs, `37` exact `k=1` bifurcation checks, and `55` general linearized symbol sweeps.
