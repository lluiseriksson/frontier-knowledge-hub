# K-Theory of Weighted Blowups & Moduli Stack M_{1,2}-bar (arXiv:2607.22918)

- **Authors:** Veronica Arena, Alessio Cela, Alberto Landi, Michele Pernice, *K-theory of weighted blowups*, arXiv:2607.22918 (`math.AG`, `math.KT`).
- **Core Results:**
  1. **Weighted Blowup $K$-Theory Presentation (`Theorem thm: main theorem`):** For a regular weighted blowup $\widetilde{\mathcal{Y}} \to \mathcal{Y}$ along $\mathcal{X}$ between smooth algebraic stacks with affine stabilizers satisfying the resolution property, proves
     $$K^\circ(\widetilde{\mathcal{Y}}) \simeq \frac{K^\circ(\mathcal{X})[t^{\pm 1}] \oplus K^\circ(\mathcal{Y})}{\langle (\gamma \cdot \alpha, i_* \alpha),\; (p(t^{-1}), 0) \rangle}, \qquad \gamma = \frac{p(t^{-1}) - p(1)}{t - 1},$$
     where $p(t^{-1}) = \lambda_{-1}^{\mathbb{G}_m}(N^\vee_{\mathcal{X}/\mathcal{Y}})$ and $(q,0)\cdot(q',0) = (q q'(1-t), 0)$, $(q,0)\cdot(0,\beta) = (q\,i^*\beta, 0)$.
  2. **Explicit $K$-Ring of $\overline{\mathcal{M}}_{1,2}$ (`Theorem thm: K-theory M12bar`):** Computes the full presentation of $K^\circ(\overline{\mathcal{M}}_{1,2})$ in terms of $s = [\mathcal{O}(-\Delta_1)]$ and the twisted Hodge bundle $u = [\mathbb{E}(\Delta_1)]$ modulo exact Laurent relations.
  3. **Relative Tangent $\lambda$-Polynomial (`Theorem thm: Lambda_poly_tangent`) & Smooth-Group Operational $K$-Theory:** Computes $\lambda_z(\mathbb{T}_{\widetilde{\mathcal{Y}}/\mathcal{Y}})$ explicitly and extends Anderson–Payne operational $K$-theory and excess intersection formulas to arbitrary smooth affine algebraic groups $G$.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_weighted_blowup_k_theory.py`) testing exact Laurent-polynomial divisibility $\gamma = (p(t^{-1}) - p(1))/(t - 1)$ for arbitrary normal weights $(w_1,\dots,w_c)$, associativity of weighted blowup multiplication $(q,0)\cdot(q',0) = (qq'(1-t), 0)$, evaluation of $\overline{\mathcal{M}}_{1,2}$ ideal relations at $(s,u)=(1,1)$ & cyclic torsion roots, and relative tangent $\lambda_z$-rational cancellations.
  - Axiom-free Lean 4.36.0 formalization (`WeightedBlowupKTheory.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
