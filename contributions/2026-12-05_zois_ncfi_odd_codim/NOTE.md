# Noncommutative Foliation Invariant (NCFI): Odd Codimension Extension and Computed Examples (arXiv:2607.05430)

- **Author:** Ioannis P. Zois (Exeter College, Oxford), *The Noncommutative Foliation Invariant (NCFI): extension to the odd codimension case and computed examples*, arXiv:2607.05430 (`math.OA`, `math.DG`, `math.KT`).
- **Core Results:**
  1. **Odd-Codimension NCFI Extension (`Section 1`):** Generalizes Zois's even-codimension Chern–Connes pairing between Connes' transverse fundamental cyclic cocycle $\varphi_{\mathcal{F}} \in HC^q(A_{\mathrm{sm}})$ on the reduced foliation $C^*$-algebra $A = C^*_r(G_{\mathcal{F}})$ and the transverse geometric module $[E_{\mathrm{sm}}] \in K_0(A)$ (from half-densities $r^*(t_{\mathbb{C}})$ on the holonomy groupoid) to **odd codimension** $q$ paired against an odd $K_1$-class.
  2. **Explicit Benchmark Values Across Even & Odd Codimension:**
     - Even-codimension fibrations: $Z(S^2 \times S^1 \to S^2) = 0$ and $Z(\mathbb{CP}^2 \times S^1 \to \mathbb{CP}^2) = 3$.
     - Odd-codimension irrational Kronecker foliation on $T^2$ ($A_\theta = C(S^1_z) \rtimes_\alpha \mathbb{Z}$, cocycle $\psi^{(2)}_1$): natural longitudinal Dirac/Connes–Thom class $[U]$ gives $Z(\mathcal{F}_\theta; [U]) = 0$ while transversal $[V]$ gives $1$; rational horizontal and vertical Kronecker foliations vanish.
     - Non-fibrational weighted Hopf foliation on $S^5$ with weights $(1,2,3)$ (quotient weighted projective orbifold $\mathbb{P}_{\mathrm{orb}}(1,2,3)$): computes rational NCFI $Z(\mathcal{F}_{1,2,3}) = \frac{7}{3}$.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_zois_ncfi_odd_codim.py`) verifying exact rational Kawasaki/weighted-orbifold arithmetic $Z(\mathcal{F}_{1,2,3}) = \frac{7}{3}$ via `Fraction`, codimension parity split $HC^{2k} \leftrightarrow K_0$ vs $HC^{2k+1} \leftrightarrow K_1$, irrational rotation $A_\theta$ crossed-product traces on $[U],[V]$, and $\mathbb{CP}^n \times S^1$ characteristic pairing counts.
  - Axiom-free Lean 4.36.0 formalization (`ZoisNcfiOddCodim.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
