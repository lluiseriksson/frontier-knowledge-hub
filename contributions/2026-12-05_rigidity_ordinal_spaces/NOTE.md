# arXiv:2611.25698 — Rigidity of Ordinal Spaces & Sorgenfrey Plane Counterexample

- **Paper**: *Rigidity of ordinal spaces* (Yi Zhou, Jiaheng Zhuang, Shuguo Zhang, 2026).
- **Main Results (Answering Velichko's Questions 1, 2, 4)**:
  1. **Sorgenfrey Plane Non-Rigidity (`Theorem 3.2`, `Corollary 3.3`, in $\mathsf{ZF}$)**: Even though the Sorgenfrey line $S$ is rigid and $S \times S$ is strongly zero-dimensional, **$R_2(S \times S)$ fails** via dyadic clopen annulus parity $a_t(z) = n \bmod 2$ on $U_{t,n} \setminus U_{t,n+1}$, refuting finite-product and strongly zero-dimensional rigidity.
  2. **Tree Property Implies Rigidity in $\mathsf{ZF}$ (`Lemma 4.2`, `Theorem 4.3`)**: Any decomposition over $\delta + 1$ injects into $C(\delta+1, S_k)$ with cardinality $\le \max\{\aleph_0, |\delta|\}$, so any regular uncountable cardinal $\kappa$ with the tree property is rigid (in $\mathsf{ZF}$, yielding $\omega_1$ rigid under $\mathsf{AD} + V = L(\mathbb{R})$).
  3. **Coherent-Family Characterization (`Theorem 5.1`, `Proposition 5.5` in $\mathsf{ZFC}$)**: For any limit ordinal $\alpha$,
     $$\alpha \text{ rigid} \iff R_2(\alpha) \iff \mathrm{CU}_2(\alpha) \iff \forall A \text{ finite non-empty},\, \mathrm{CU}_A(\alpha) \iff \operatorname{cf}(\alpha) \text{ rigid}.$$
     Hence $\omega_1$ is **not rigid** in $\mathsf{ZFC}$ (via Bergfalk's nontrivial coherent family), every limit ordinal of cofinality $\omega$ is rigid, under $\mathsf{PID}$ every $\operatorname{cf}(\alpha) > \omega_1$ is rigid, and under $V = L$ no uncountable successor cofinality is rigid.

## 1. Key Exact Finite & Algebraic Cocycle Mechanics

1. **Symmetric-Difference Parity Cocycle (`Lemma 5.3`, `Eq. 5.2`)**:
   - Given binary coherent family $f_\xi : \xi \to \mathbb{Z}_2$, disagreement sets $D_{\xi\eta} = \{\zeta < \xi : f_\xi(\zeta) \ne f_\eta(\zeta)\}$ obey $D_{\zeta\xi} \mathbin{\triangle} D_{\zeta\eta} = D_{\xi\eta} \cap \zeta$, yielding $\varepsilon_{\zeta\xi} \oplus \varepsilon_{\zeta\eta} = |D_{\xi\eta} \cap \zeta| \bmod 2$ and the exact step-difference coboundary:
     $$h_\xi(\zeta) \oplus h_\eta(\zeta) = f_\xi(\zeta) \oplus f_\eta(\zeta) \qquad (\zeta < \xi \le \eta),$$
     so $a = \bigcup_\eta (h_\eta \oplus f_\eta)$ globally translates uniformizations of $\Phi$ and $\langle h_\eta \rangle$.

2. **Finite Binary Packing (`Proposition 2.3`)**:
   - Embedding any finite $A$ ($|A| \le 2^m$) into $\{0,1\}^m$ splits finite disagreement sets $\bigcup_{i < m} F_i$ into a finite union of finite sets, reducing $\mathrm{CU}_A(\delta)$ to $\mathrm{CU}_2(\delta)$.
