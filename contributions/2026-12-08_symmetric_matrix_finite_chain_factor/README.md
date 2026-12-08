# Minimal Factorization of Symmetric Matrices over Finite Chain Rings (`arXiv:2612.11326`)

- **Cycle:** `#1860` | **Contrib:** `#18371` | **Domain:** `cs.IT` (Information Theory & Coding / Algebra over Rings)
- **Paper:** *Minimal factorization of symmetric matrices over finite chain rings*, `arXiv:2612.11326`
- **Python Verifier:** [`verify_symmetric_matrix_finite_chain_factor.py`](./verify_symmetric_matrix_finite_chain_factor.py) (`python -W error`, exact integer/modular arithmetic)
- **Lean 4.36.0 Module:** [`lean/SymmetricMatrixFiniteChainFactor.lean`](./lean/SymmetricMatrixFiniteChainFactor.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Symmetric Congruence Normal Forms Over Odd Finite Fields (`cong-chain-odd`):** Every non-singular rank-$r$ symmetric matrix $A$ over an odd-characteristic finite field $F$ is congruent either to $I_r$ ($\det A \in (F^\times)^2$) or to $I_{r-1} \oplus [z]$ ($\det A \notin (F^\times)^2$).
2. **Witt Orthogonal Decomposition & Residue Hyperbolic Reduction (`Witt`, `residuehyper`):** Finite symmetric bilinear forms orthogonally split into $(V_t) \perp (V_h) \perp (V_a)$ (totally isotropic, hyperbolic, anisotropic), while complete DVR matrices lift congruently via $U \oplus \omega V$.
3. **Artinian Congruence Lifting (`TDVR-CDVR`, `conglift`):** Over local chain rings $T \cong \mathcal{D}/(m^e)$ with $2 \in T^\times$, any unimodular residue factorization $\bar{A} = \bar{P}\bar{B}\bar{P}^T$ over $T/m$ lifts Hensel-constructively to $A = P B P^T$ over $T$, preserving determinant square-class invariance ($\det A = (\det P)^2 \det B$).
