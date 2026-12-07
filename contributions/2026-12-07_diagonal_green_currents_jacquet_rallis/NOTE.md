# Cycle #1403 — Periods of Diagonal Green Currents and Derivatives of Jacquet–Rallis Orbital Integrals

- **Source:** [arXiv:2612.07621](https://arxiv.org/abs/2612.07621) (`math.NT`)
- **Author:** Congling Qiu
- **Scope:** Exact rational (`fractions.Fraction` / $\mathbb{Q}(i)$) and exterior-algebra matrix verification of the Jacquet–Rallis archimedean Green-current framework: unitary Cayley spectral chart $g_\xi(M) = -\xi(I - iM)(I + iM)^{-1} \in U(n+1)$ (`lem:spectralchart`) preserving $g^* g = I$, incidence locus equivalence $M \ell \subseteq \ell \iff g \ell = \ell$ (`lem:incidence`), Cayley–Hamilton functional calculus truncation `prop:fc` ($X^n + \sum c_j X^j = 0 \implies h_{\mathrm{mat}}(X) = \sum_{j=0}^n a_j(p_X) X^j$), exterior Clifford superconnection anticommutator $\{\iota_s, \iota_s^*\} = \|s\|^2 I$ (`prop:superconnection`), and hyperbolic-disk displacement ratio `eq:displacement`, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`/$\mathbb{Q}(i)$): [`verify_diagonal_green_currents_jacquet_rallis.py`](verify_diagonal_green_currents_jacquet_rallis.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`DiagonalGreenCurrentsJacquetRallis.lean`](lean/DiagonalGreenCurrentsJacquetRallis.lean)
