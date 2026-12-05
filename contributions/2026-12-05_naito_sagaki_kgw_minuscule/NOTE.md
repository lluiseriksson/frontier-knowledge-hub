# Explicit 3-Point K-Theoretic Gromov-Witten Invariants for Flag Manifolds (arXiv:2608.00359)

- **Authors:** Satoshi Naito, Daisuke Sagaki, *Explicit description of certain 3-point K-theoretic Gromov-Witten invariants for flag manifolds*, arXiv:2608.00359 (`math.QA`, `math.AG`, `math.CO`).
- **Core Results:**
  1. **Positivity / Explicit Quantum Bruhat Graph Formula (`Theorem ithm:minuscule`):** For any minuscule fundamental weight $\varpi_i$ ($\langle\varpi_i,\vartheta^\vee\rangle = 1$), Weyl-orbit weight $\lambda = x\varpi_i$ ($x \in W$), Schubert/opposite classes $\mathcal{O}_u, \mathcal{O}^w$, and effective degree $d \in Q^{\vee,+}$, proves the torus-equivariant 3-point genus-0 KGW invariant on $X = G/B$ has an explicit positive-sign expansion
     $$\langle \mathcal{O}(-\lambda), \mathcal{O}^w, \mathcal{O}_u \rangle_d = \sum_{\mathbf{m} \in \mathbf{R}_{w,u,d}} \mathbf{e}^{\operatorname{end}(\mathbf{m}_\beta)\lambda} \in K_T(\mathrm{pt}) = \mathbb{Z}[\Lambda].$$
  2. **Generalized Quantum Chevalley Formula (`Theorem ithm:gchevalley`):** Computes $\mathcal{O}(-\lambda) \star \mathcal{O}^w$ in $QK_T(X)$ over $\mathbf{M}_w$, showing trivial quantum weight ($\operatorname{qwt}(\mathbf{m}) = 0$) at $w = e$.
  3. **Minuscule Generalized Divisor Axiom (`Theorem ithm:gdivisor`):** When $\langle\lambda, d\rangle = 0$ ($d_j = 0$ whenever $\langle\lambda, \alpha_j^\vee\rangle \neq 0$), reduces $\langle\mathcal{O}(-\lambda), \mathcal{O}^w, \mathcal{O}_u\rangle_d$ to ordinary $K$-theory multiplication $\langle\mathcal{O}(-\lambda)\cdot \mathcal{O}^w, \mathcal{O}_u\rangle_d$.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_naito_sagaki_kgw_minuscule.py`) constructing type-$A_{n-1}$ ($n = 3, 4$) Quantum Bruhat Graphs $\mathrm{QBG}(S_n)$, verifying $\langle x\varpi_i, \alpha^\vee\rangle \in \{-1, 0, +1\}$ for all coroots $\alpha^\vee$, length-drop quantum edge condition $\ell(w s_\alpha) = \ell(w) - 2\operatorname{ht}(\alpha^\vee) + 1$, and zero-quantum-edge paths starting at $e$.
  - Axiom-free Lean 4.36.0 formalization (`NaitoSagakiKgwMinuscule.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
