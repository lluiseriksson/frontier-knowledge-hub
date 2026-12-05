# Higher Algebraic K-Groups of Arithmetically Equivalent Number Fields (arXiv:2607.26685)

- **Author:** Ryo Komiya, *On the higher algebraic $K$-groups of arithmetically equivalent number fields*, arXiv:2607.26685 (`math.NT`, `math.KT`).
- **Core Results:**
  1. **$K$-Equivalence & Almost $K$-Equivalence (`Main Theorem A`):** If number fields $k_1, k_2$ are arithmetically equivalent ($\zeta_{k_1}(s) = \zeta_{k_2}(s)$), then all odd-degree algebraic $K$-groups of rings of integers are globally isomorphic:
     $$K_{2n+1}(\mathcal{O}_{k_1}) \simeq K_{2n+1}(\mathcal{O}_{k_2}) \quad (n \ge 0),$$
     and for every prime $p \nmid 2\nu_{k_1,k_2}$ ($p \nmid \nu_{k_1,k_2}$ if either field is totally imaginary), $K_{2n}(\mathcal{O}_{k_1})[p^\infty] \simeq K_{2n}(\mathcal{O}_{k_2})[p^\infty]$ via Rost–Voevodsky (Quillen–Lichtenbaum) continuous étale cohomology, refining Komatsu's bound (`p \nmid [L : k_1]`) with $\nu_{k_1,k_2} \mid [L : k_1]$.
  2. **Infinite Families of Non-Isomorphic $K$-Equivalent Fields (`Main Theorem B`):** Any pair of locally integrally equivalent totally imaginary number fields is globally $K$-equivalent across all degrees $n \ge 0$, producing infinitely many pairs of non-isomorphic fields with isomorphic higher $K$-groups.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_komiya_arith_equiv_k_groups.py`) testing Gassmann triples $(G, H_1, H_2)$ (conjugacy-class / cycle-type equality $|H_1 \cap C|/|H_1| = |H_2 \cap C|/|H_2|$ across non-conjugate subgroups in $\mathrm{GL}_3(\mathbb{F}_2)$ / $S_7$), Frobenius/Borel $K$-rank parity conservation ($r_1, r_2$, roots of unity $w_k$, discriminant), and $\nu_{k_1,k_2} \mid [L : k_1]$ divisibility bounds.
  - Axiom-free Lean 4.36.0 formalization (`KomiyaArithEquivKGroups.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
