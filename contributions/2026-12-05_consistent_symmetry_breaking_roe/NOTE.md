# Consistent Symmetry Breaking and Topological Phases (arXiv:2607.28181)

- **Authors:** Yuezhao Li, Guo Chuan Thiang, *Consistent symmetry breaking and topological phases*, arXiv:2607.28181 (`math-ph`, `cond-mat.mes-hall`, `math.KT`).
- **Core Results:**
  1. **Symmetry Breaking Equivariant Roe Diagram:** Across the directed system $\mathfrak{S}$ of finite-index subgroups $H \subseteq G \subseteq \Gamma$ acting properly and cocompactly on a proper metric space $X$, canonical forgetful inclusions $\iota_{H\backslash G} : C^*(X)^G \to C^*(X)^H$ satisfy functorial consistency $\iota_{K\backslash G} = \iota_{K\backslash H} \circ \iota_{H\backslash G}$, defining the colimit symmetry-breaking Roe $C^*$-algebra $C^*(X)^{\mathfrak{S}}$.
  2. **Canonical Weak / Strong K-Theory Dichotomy (`eq:informal.weak.strong`):** Defines the universal short exact sequence of abelian groups
     $$0 \longrightarrow \mathrm{wK}_*(C^*(X)^G) \longrightarrow K_*(C^*(X)^G) \longrightarrow \mathrm{sK}_*(C^*(X)^G) \longrightarrow 0,$$
     separating weak classes (arbitrarily divisible in $K_*(C^*(X)^{\mathfrak{S}})$) from quantized strong classes, generalizing $K^0(\mathbb{T}^d) \simeq \mathbb{Z}^{2^{d-1}}$ ($1$ strong top-dimensional invariant plus $2^{d-1}-1$ lower-dimensional stacking weak invariants) to arbitrary discrete, real ($KO$/$KR$), and $2$-cocycle twisted magnetic symmetries.
  3. **Macroscopic Coarse Comparison:** For $\Gamma \simeq \mathbb{Z}^d$ and the integer Heisenberg group, the forgetful map $K_*(C^*(X)^G) \to K_*(C^*(X))$ induces isomorphisms on $\mathrm{sK}_*$, whereas for general crystallographic groups surjectivity onto macroscopic $K_*(C^*(X))$ fails at finite index yet holds from the colimit of strong quotients (`cor:existence.strong.colimit`).
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_consistent_symmetry_breaking_roe.py`) checking $\mathbb{Z}^d$ lattice coarse-graining multiplication factors $[G:H] = \prod m_i$ on $K^0(\mathbb{T}^d) \simeq \mathbb{Z}^{2^{d-1}}$ binomial weak/strong Chern decomposition, divisibility of lower-degree classes vs. degree-$d$ quantization, and $\mathrm{U}(1)$ 2-cocycle associativity.
  - Axiom-free Lean 4.36.0 formalization (`ConsistentSymmetryBreakingRoe.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
