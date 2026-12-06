# Quantum Cellular Automata Are a Coarse Homology Theory (arXiv:2603.10501)

- **Author:** Matthias Ludewig (Universität Greifswald), *Quantum cellular automata are a coarse homology theory*, arXiv:2603.10501 (`math.KT`, `math-ph`, `math.GT`).
- **Core Results:**
  1. **Coarse Homology Spectrum $Q(X)$ Realizing $\mathrm{QCA}(X)$ in Degree $0$ (`Main Theorem`, `Section 1`):** Formulates quantum cellular automata on general bornological coarse spaces $X$ via cocontinuous finite-dimensional $C^*$-algebra nets and introduces Azumaya nets $\mathbf{Az}(X)$ ($\mathcal{A} \otimes \mathcal{A}' \cong \mathcal{B}$ for a local matrix net $\mathcal{B}$). Defining the colimit spectrum $Q(X) = \operatorname{colim}_{n\to\infty} \Omega^{n+1} K(\mathbf{Az}(X \otimes \mathbb{R}^n))$ in the sense of Bunke–Engel, proves $Q$ is a coarse homology theory with $Q_0(X) \cong \mathrm{QCA}(X)$.
  2. **$\Omega$-Spectrum Delooping & Higher-Dimensional GNVW Index (`Eqs. QCA Z^n, Section 1`):** Uses coarse Mayer–Vietoris excision directly to recover Ji–Yang's $\Omega$-spectrum delooping $Q(X \otimes \mathbb{Z}) \simeq \Omega Q(X)$ and establishes the canonical index isomorphism
     $$\mathrm{QCA}(\mathbb{Z}^n) \cong K_0(\mathbf{Az}(\mathbb{Z}^{n-1})),$$
     recovering the $1$-dimensional Gross–Nesme–Vogts–Werner (GNVW) index at $n = 1$ and extending it to all spatial dimensions.
- **Verification Scope:**
  - Exact zero-float integer/rational GNVW $K_0$-index & Azumaya-net tensor Python verifier (`verify_ludewig_qca_coarse_homology.py`) checking multiplicativity of GNVW rational flow indices $\operatorname{ind}(\alpha\beta) = \operatorname{ind}(\alpha)\operatorname{ind}(\beta)$ and shift-additivity $\operatorname{ind}(S_{p/q} \otimes S_{r/s}) = \frac{pr}{qs}$ in $\log \mathbb{Q}^\times_{>0} \cong K_0(\mathbf{Az}(\mathrm{pt}))$, finite controlled-propagation entourage closure ($E \circ F$ and $E^{-1}$ composition triangles on $\mathbb{Z}^d$ lattices), and coarse Mayer–Vietoris half-space decomposition invariance $X = X_- \cup X_+$.
  - Axiom-free Lean 4.36.0 formalization (`LudewigQcaCoarseHomology.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
