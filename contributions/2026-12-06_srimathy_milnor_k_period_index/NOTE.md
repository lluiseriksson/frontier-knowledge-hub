# Cycle #1022 - Srinivasan Srimathy (arXiv:2510.03603): Mod-p Milnor K-Theory and Period-Index Bounds in Imperfect Residue Characteristic

- **Source:** arXiv:2510.03603 (*On Milnor $K$-theory in the imperfect residue case and applications to period-index problems*, Srinivasan Srimathy).
- **Topic:** Introduces pseudo-perfect extensions $\mathcal{L}/\mathcal{K}$ of $(0, p)$-mixed characteristic complete discrete valued fields and proves that $\operatorname{Res}^i_{\mathcal{L}/\mathcal{K}}: K_i(\mathcal{K})/p \to K_i(\mathcal{L})/p$ vanishes for all $i \ge 2$ ($p \neq 2$), proving Bhaskhar-Haase's conjecture $\mathrm{Br}_p\dim(\mathcal{K}) \le \mathscr{R}_p(\kappa) + 1$ and sharpening semi-global uniform period-index bounds.
- **Key Verified Facts:**
  - Exact Milnor $K$-theory mod-$p$ symbol collapse checks ($p \in \{3, 5, 7, 11\}$): verifying multilinear bilinearity, Steinberg identity, and $p$-th power vanishing $p \{u, v\} \equiv 0 \pmod p$ under pseudo-perfect $p$-basis / regular-parameter root extensions, plus the $p=2$ Br($\kappa$)[2] obstruction.
  - Exact verification of pseudo-rank period-index inequalities $\mathscr{R}_{ps}(\mathcal{K}) = \mathscr{R}_p(\kappa) + \dim(\mathcal{R})$, $\mathrm{Br}_p\dim(F) \le \mathscr{R}_{ps}(\mathcal{K}) + 1$, and $\mathrm{gssd}_p^2(F) \le 2(\mathscr{R}_{ps}(\mathcal{K}) + 1)$.
  - 20 Lean 4 theorems formally check pseudo-rank bounds, residue $p$-rank extensions, and uniform splitting exponents in pure constructive `Nat`.
