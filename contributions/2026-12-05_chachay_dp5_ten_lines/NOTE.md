# Quadratically Enriched Count of Lines on Smooth Del Pezzo Surface of Degree 5 (arXiv:2607.29194)

- **Author:** Victor Chachay, *A quadratically enriched count of lines on a smooth del Pezzo surface of degree 5*, arXiv:2607.29194 (`math.AG`, `math.KT`).
- **Core Results:**
  1. **Universal Quadratic Euler Degree (`Main Theorem`):** For any smooth del Pezzo surface $S$ of degree $5$ over a perfect field $k$ with $\operatorname{char}(k) \neq 2$, viewing $S$ as a linear section of the quintic del Pezzo threefold $V_5 \hookrightarrow \mathrm{Gr}(5,2) \hookrightarrow \mathbb{P}^9$ realizes the Hilbert scheme of lines on $S$ as the zero-locus of a global section of a relatively orientable rank-2 bundle $\mathcal{E}$ over $\mathbb{P}^2 \cong \mathfrak{H}(V_5)$, with Chow–Witt Euler class degree
     $$\deg^{\mathrm{CW}} e(\mathcal{E}) = 2 + 4h \in \mathrm{GW}(k), \qquad h = 1 + \langle -1 \rangle.$$
  2. **Petersen Diagram & Galois Twists (`Boitrel` classification over $\mathbb{R}$):** Rank $(2 + 4h) = 10$ recovers the classical $10$ $(-1)$-curves arranged in the Petersen graph ($4$ exceptional $E_i$ plus $6$ strict transforms $D_{ij}$); over $\mathbb{R}$, $\mathrm{Gal}(\mathbb{C}/\mathbb{R})$ acts with $10$, $4$, or $2$ real lines matching signature $\operatorname{sgn}(2 + 4h) = 2$ since $\operatorname{sgn}(h) = 0$.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_chachay_dp5_ten_lines.py`) checking $\mathrm{GW}(k)$ rank/signature conservation ($\operatorname{rank}(2+4h)=10$, $\operatorname{sgn}(2+4h)=2$), Petersen graph invariants ($10$ vertices, $15$ edges, $3$-regularity, $\deg 5$ del Pezzo intersection pairing), and $N_{\mathrm{SL}_2}$-equivariant Bott residue localization summations.
  - Axiom-free Lean 4.36.0 formalization (`ChachayDp5TenLines.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
