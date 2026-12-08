# Learning from the Classical Part of Quantum Echoes (`arXiv:2612.11329`)

- **Cycle:** `#1863` | **Contrib:** `#18374` | **Domain:** `quant-ph` (Quantum Chaos, OTOCs & Representation Theory)
- **Paper:** *Learning from the classical part of quantum echoes*, `arXiv:2612.11329`
- **Python Verifier:** [`verify_quantum_echoes_otoc_dimension.py`](./verify_quantum_echoes_otoc_dimension.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/QuantumEchoesOtocDimension.lean`](./lean/QuantumEchoesOtocDimension.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Abelian / Symmetrized $k$-OTOC Space Dimension Bound (`Eq. dim`):** The $k$-cycle abelian subspace dimension for $2$-basis local-invariant spin operators obeys $\dim \mathcal{A}_{\mathrm{ab}}^{(k)} \le k(k/2 + 1)$ (equivalently $2\dim \le k(k+2)$), strictly polynomial in $k$ despite $4^n$ operator space growth.
2. **Simultaneous Total-Spin & Cycle Sector Orthogonalization:** Mutual orthogonal projectors $\Pi^{j'} \Pi^{j,l} = \delta_{j,j'} \Pi^{j,l}$ decompose $\hat{\Omega}\Pi^{j,l} = e^{2\pi i l/k}\Pi^{j,l}$ with vanishing trace sum $\sum_{l=0}^{k-1} \omega_k^l = 0$ ($k \ge 2$).
3. **Hermitian $k$-OTOC Phase Moment Bounds (`Eq. kotoc-phase`, `Eq. otoc-kotoc-bound`):** Exact rational roots-of-unity Chebyshev moment checks for unitary spectra $M = U^\dagger \mathcal{O}_x U \mathcal{O}_y$, verifying $0 \le 1 - \mathrm{kOTOC} \le \dots$ across exact cyclotomic & real spin chains.
