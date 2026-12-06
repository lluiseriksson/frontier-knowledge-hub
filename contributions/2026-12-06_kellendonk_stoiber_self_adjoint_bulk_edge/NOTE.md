# Cycle #1024 - Kellendonk-Stoiber (arXiv:2510.01368): Self-Adjoint Extensions, Affiliation, and Relative Bulk-Edge Correspondence

- **Source:** arXiv:2510.01368 (*The role of self-adjoint extensions in the bulk-edge correspondence*, Johannes Kellendonk & Tom Stoiber).
- **Topic:** Resolves anomalous violations of Hatsugai's bulk-edge correspondence ($\sigma_b = \sigma_e$) for unbounded Hamiltonians with varying boundary conditions via $C^*$-algebraic affiliation ($F(\hat{H}) \in M_N(\hat{\mathcal{A}}^\sim)$ or resolvent affiliation + semiboundedness), a relative bulk-difference-interface correspondence, and $K$-theory classes of von Neumann unitary boundary extensions accounting directly for boundary-induced edge modes.
- **Key Verified Facts:**
  - Exact integer verification of the Toeplitz bulk-edge boundary index map $\partial: K_0(C(S^1)) \to K_1(\mathcal{K}) \cong \mathbb{Z}$ via truncated shift matrices $S^m$ ($\operatorname{ind}(S^m) = \dim\ker(S^{*m}) - \dim\ker(S^m) = m$ matching $-\operatorname{wind}(z^{-m})$) and boundary rank-defect projection $I - S^m S^{*m}$.
  - Exact Cayley transform & von Neumann deficiency index $(n_+, n_-)$ unitary boundary extension checks on discrete symmetric momentum operators, verifying how changing the boundary extension unitary $U \mapsto V$ shifts spectral flow $\Delta \mathrm{Sf} = \operatorname{index}(U^* V)$ cleanly in $\mathbb{Z}$.
  - 20 Lean 4 theorems verify Toeplitz kernel/cokernel index differences, deficiency index symmetry $n_+ = n_-$, and Chern/spectral-flow additivity in pure constructive `Nat`.
