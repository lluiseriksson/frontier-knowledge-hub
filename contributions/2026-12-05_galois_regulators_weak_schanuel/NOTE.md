# Algebraic Independence of Galois Number-Field Regulators Under WSC (`arXiv:2611.41051`)

- **Paper:** Yoshichika Iizuka (Gakushuin University) and Yutaka Konomi (Meijo University), *Algebraic independence of regulators of number fields Galois over the rational number field under the weak Schanuel conjecture* (`arXiv:2611.41051`).
- **Core Number-Theoretic Results Formalized:**
  1. **Pairwise Regulator Independence & Ratio Transcendence (`thm:galois-pair-criterion`, `cor:ratio-transcendence`, `lem:same-real-part-ratio`):**
     For two Galois extensions $K_1, K_2 / \mathbb{Q}$ assuming the Weak Schanuel Conjecture (WSC), $\mathrm{reg}(K_1), \mathrm{reg}(K_2)$ are algebraically independent over $\mathbb{Q}$ iff $r(K_1) > 0$, $r(K_2) > 0$, and maximal real subfields $K_1^+ \ne K_2^+$. Whenever $K_1^+ = K_2^+$, either $K_1 = K_2$ (non-Galois $K_1^+/\mathbb{Q}$) or both are CM fields over the same totally real subfield with $\mathrm{reg}(K_i)/\mathrm{reg}(K_i^+) \in \{1, 2^{r(K_i)}, 2^{r(K_i)-1}\} \subseteq \mathbb{Q}_{>0}$, making $\mathrm{reg}(K_1)/\mathrm{reg}(K_2) \in \mathbb{Q}_{>0}$ unconditionally (dichotomy: rational iff $K_1^+ = K_2^+$, otherwise transcendental).
  2. **Multi-Field Algebraic Independence Criterion (`thm:main-algebraic-independence`, `lem:intersection-rank-zero`, `lem:relative-rank`):**
     If $r(K_i) > 0$ for $1 \le i \le m$ and $r(K_i \cap K_j) = 0$ (equivalently $K_i^+ \cap K_j^+ = \mathbb{Q}$, i.e. $K_i \cap K_j$ is $\mathbb{Q}$ or imaginary quadratic), then $\mathrm{reg}(K_1), \dots, \mathrm{reg}(K_m)$ are algebraically independent over $\mathbb{Q}$ via multidegree separation of homogeneous regulator polynomials evaluated on linearly independent $\log$ of positive real units.
  3. **Exact Quartic CM & Biquadratic Counterexamples (`ex:distinct-maximal-real-subfields`):**
     - Distinct Galois CM fields $\mathbb{Q}(\sqrt{10}, \sqrt{-21})$ and $\mathbb{Q}(\sqrt{10}, \sqrt{-42})$ share $K_i^+ = \mathbb{Q}(\sqrt{10})$ and $\mathrm{reg} = 2\log(3+\sqrt{10})$ (`ratio = 1`), showing $K_1 \ne K_2$ cannot replace $K_1^+ \ne K_2^+$.
     - Totally real biquadratic tuple $K_1=\mathbb{Q}(\sqrt{2}), K_2=\mathbb{Q}(\sqrt{3}), K_3=\mathbb{Q}(\sqrt{6}), K_4=\mathbb{Q}(\sqrt{2},\sqrt{3})$ satisfies $K_i^+ \ne K_j^+$ pairwise yet obeys exact determinant-index relation $I \cdot \mathrm{reg}(K_4) = 4\,\mathrm{reg}(K_1)\mathrm{reg}(K_2)\mathrm{reg}(K_3)$ ($|\det M_{K_4}^{(4)}| = 4 R_1 R_2 R_3$, exact fundamental index $I = 2$), showing pairwise distinct $K_i^+$ is insufficient for $m \ge 3$!
- **Artifacts:**
  - Exact algebraic-unit, determinant & rank-identity verifier: `verify_galois_regulators_weak_schanuel.py`
  - Zero-axiom Lean 4 formalization: `GaloisRegulatorsWeakSchanuel.lean`
