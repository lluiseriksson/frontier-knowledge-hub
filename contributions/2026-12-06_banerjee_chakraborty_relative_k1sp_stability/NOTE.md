# Improved Injective Stability for Relative $\mathrm{K_1Sp}$-Groups (arXiv:2604.09476)

- **Authors:** Sourjya Banerjee (IIT Hyderabad), Kuntal Chakraborty (ISI Kolkata), *Improved injective stability for relative $\mathrm{K_1Sp}$-groups*, arXiv:2604.09476 (`math.KT`, `math.AC`).
- **Core Results:**
  1. **Relative Vorst Theorem & Karoubi Periodicity Sequence (`Theorem rvthorem`):** For a regular $k$-spot $R = A_{\mathfrak{p}}$ and smooth ideal $I \subset R$ ($R/I$ regular), proves $\mathrm{S}(n, R[X], I[X]) = \mathrm{E}(n, R[X], I[X])$ for linear $n \ge 3$ and symplectic $n \ge 6$ via Lindel–Nashier étale-spot reduction, introduces the relative elementary symplectic Witt group $W_E(R, I)$, and fits it into a relative Karoubi periodicity sequence.
  2. **Improved Relative $\mathrm{K_1Sp}(R,I)$ Stability Bounds & Stably Free $4$-Folds (`Theorem mt`, `Theorem sc`):** For a smooth affine $k$-variety $X = \operatorname{Spec}(R)$ ($\operatorname{char}(k) \ne 2$, $\dim X = d$) and smooth ideal $I \subset R$, improves the Vaseršteĭn injective stability bound for $\mathrm{K_1Sp}(R, I)$ (and Laurent extensions $\mathrm{K_1Sp}(R[T^{\pm 1}], I[T^{\pm 1}])$) to:
     - $d + 1$ for odd $d \ge 5$;
     - $d$ for even $d \ge 6$ when $k$ is a perfect $C_1$ field or $k = \mathbb{R}$ with $X(\mathbb{R}) = \emptyset$;
     - $d - 1$ for odd $d \ge 7$ when $k = \bar{k}$ with $1/d! \in k$;
     together with symplectic completion $\mathrm{Um}_{d+1}(R,I) = e_1 \mathrm{Sp}_\varphi(R,I)$ and a criterion for freeness of stably free modules over smooth real $4$-folds with $X(\mathbb{R}) = \emptyset$.
- **Verification Scope:**
  - Exact zero-float finite-ring/symplectic matrix Python verifier (`verify_banerjee_chakraborty_relative_k1sp_stability.py`) verifying relative symplectic group axioms $M^T J_m M \equiv J_m \pmod I$ ($M \equiv I_{2m} \pmod I$) over $\mathbb{Z}[X]/(I)$, explicit elementary symplectic transvection generators in $\mathrm{ESp}_{2m}(R, I)$ ($M^T J_m M = J_m$ and $\det M = 1$), Bass–Milnor–Serre / Vaseršteĭn bound comparisons ($\max\{3, d+2\}$ vs $d+1$, $d$, $d-1$), and relative excision lift homomorphisms $\mathrm{E}(n, R\oplus I, 0\oplus I) \to \mathrm{E}(n, R, I)$.
  - Axiom-free Lean 4.36.0 formalization (`BanerjeeChakrabortyRelativeK1spStability.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
