# arXiv:2612.05974 — Coarsening of Emergent Chiral Order in a Frustrated Triangular-Lattice Magnet (Cycle #363)

- **Paper:** *Coarsening of Emergent Chiral Order in a Frustrated Triangular-Lattice Magnet* (`arXiv:2612.05974`, `cond-mat.stat-mech`, Chance A. Woodson, Ali Rayat, Vinicius Yu Okubo, Kotaro Shimizu, Hae Yong Kim, and Gia-Wei Chern)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #363 (`6,220 / 6,220` cumulative Lean theorems)
- **Verification Status:** **CLEAN PASS** (Pure-stdlib exact $\QQ(\sqrt{2},\sqrt{3})$ first-principles Hessian/perturbation verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **First-Principles $\QQ(\sqrt{2},\sqrt{3})$ Derivation of the $8 \times 8$ Tetrahedral Hessian (`Appendix \ref{app:fluctuation-kernel}`):**
   - Constructed the 4-sublattice regular tetrahedral reference vectors $\mathbf{S}_\mu^{(0)}$ (`app:eq:tetrahedral-reference`) and orthonormal local tangent frames $(\mathbf{e}_{\mu 1}, \mathbf{e}_{\mu 2})$ (`app:eq:local-frame`), verifying exact inner products `-1/3`, zero net magnetization, and scalar chirality $\pm 4/(3\sqrt{3})$.
   - Summed the constrained second-derivative Hessian `app:eq:constrained-hessian` across every nearest-neighbor $J$ bond and all 3 symmetry orientations of the 4-spin diamond plaquette $\mathcal{T}_p$ (`eq:fourspin`), reproducing $\mathsf{D} = (2J + \frac{32K}{3})I_2$ and every single entry of $\mathsf{A}_{1,2,3}, \mathsf{B}_{1,2,3}, \mathsf{C}_{1,2,3}$ (`app:eq:A-matrices`, `\ref{app:eq:B-matrices}`, `\ref{app:eq:C-matrices}`) with zero free parameters.

2. **Exact Four-Sector Decomposition & $\mathbf{k}=0$ Spectrum (`app:eq:sector-kernel`, `app:eq:k0-spectrum`):**
   - Verified the $4 \times 4$ parity decomposition $\mathcal{K}_{s_1 s_2}(\mathbf{k})$ yields exact $\mathbf{k}=0$ spectrum $\{0^{(3)}, (\frac{32K}{3})^{(2)}, [\frac{16(J+4K)}{3}]^{(3)}\}$, confirming exact Goldstone cancellation in `(++),(+-),(-+)` and vanishing $J$-mass in the `(-,-)` wall-forming doublet.

3. **Order-$p^4$ Degenerate Perturbation Theory & Sixfold Wall Stiffness (`Appendix \ref{app:domain-wall-expansion}`):**
   - Expanded $\mathcal{K}_{\rm w}(k, \theta)$ symbolically in Fourier angle harmonics up to $O(p^4)$, verifying $d_{2,0} = \frac{3J-8K}{6}$, $d_{2,2} = \frac{3J+4K}{6}$, $\mathsf{M}(\theta)^2 = I_2$, $O(p^2)$ eigenvalues $\{-2K, J - \frac{2K}{3}\}$, and exact Rayleigh--Schrödinger $O(p^4)$ branches `app:eq:lower-wall-branch` ($\frac{2K}{9}+\frac{J}{96} + (\frac{7K}{72}+\frac{J}{96})\cos 6\theta$) and `app:eq:upper-wall-branch` ($\frac{4K}{9}-\frac{7J}{96} - (\frac{7K}{72}+\frac{J}{96})\cos 6\theta$), confirming strict positivity of the $J=0$ quartic floor $\frac{1}{8}K > 0$ stabilizing the negative-$p^2$ wall mode.

## Artifacts
- Zero-float Python verifier: [`verify_tetrahedral_coarsening.py`](verify_tetrahedral_coarsening.py)
- Deterministic JSON certificate: [`cert_tetrahedral_coarsening.json`](cert_tetrahedral_coarsening.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`TetrahedralCoarsening.lean`](TetrahedralCoarsening.lean)
