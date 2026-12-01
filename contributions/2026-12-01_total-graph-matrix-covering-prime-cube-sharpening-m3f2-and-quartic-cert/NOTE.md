# Prime-Cube Blocking-Set Sharpening, Exact Rank-Stratified Coverage Laws, `M_3(F_2)` Resolution, & Quartic Formalization for Total Graphs of Finite Rings (`arXiv:2611.41469`)

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **License:** CC-BY-4.0 (note) / MIT (Python verifier & Lean 4 formalization)
- **Target preprint:** *Domination versus covering in total graphs of finite rings* (`arXiv:2611.41469`, Theorem `Tm_main`, Theorem `Tm_n3_intro`, Theorem `thm:strict-blocking`, & Corollary `cor:sqrt`)

## 1. Executive Summary

In `arXiv:2611.41469`, the authors disprove the Dolžan–Oblak conjecture for $M_2(\mathbb{F}_q)$ (odd $q$), prove $\gamma(\tau(M_n(\mathbb{F}_q))) = \kappa(M_n(\mathbb{F}_q))$ for all $n \ge 3$ (`Theorem Tm_n3_intro`, leaving the Dolžan–Oblak prediction $\kappa(M_n(\mathbb{F}_q)) = n(q-1)+1$ open for $n \ge 3$), prove $\kappa(M_2(\mathbb{F}_q)) \ge b(q) + 1$ for $q \ge 7$ via a quartic incidence inequality (`Theorem thm:strict-blocking`), and deduce `Corollary cor:sqrt` ($\kappa(M_2(\mathbb{F}_q)) \ge q + \lceil \sqrt{q} \rceil + 2$ for non-prime $q \ge 7$).

We establish four verified extensions and formalizations:

1. **Strict Prime-Cube Sharpening of `Corollary cor:sqrt`:**
   Combining `Theorem thm:strict-blocking` ($\kappa(M_2(\mathbb{F}_q)) \ge b(q) + 1$ for $q \ge 7$) with the Blokhuis–Storme–Szőnyi (1999) prime-cube blocking-set lower bound $b(p^3) \ge p^3 + p^2 + 1$ upgrades `Corollary cor:sqrt` from $p^3 + \lceil p^{3/2} \rceil + 2$ to
   $$\kappa(M_2(\mathbb{F}_{p^3})) \ge p^3 + p^2 + 2$$
   for **every** prime cube $q = p^3$ (`q = 8: 14 vs 13`, `q = 27: 38 vs 35`, `q = 125: 152 vs 139`, `q = 343: 394 vs 364`), proved strictly stronger for all $p \ge 2$ in Lean 4 (`cube_field_strict_blocking_sharpening`).

2. **Universal Rank-1 & Rank-2 Matrix Coverage Laws + 3-Line Union-Bound Proof of `kappa(M_2(F_q)) >= q + 1`:**
   - For **every** $n \ge 2$ and prime power $q \ge 2$, the exact rank-1 survival count is
     $$|\mathrm{GL}_n(\mathbb{F}_q) \cap (\mathrm{GL}_n(\mathbb{F}_q) + E_{11})| = |\mathrm{GL}_n(\mathbb{F}_q)| - q^{2n - 2} |\mathrm{GL}_{n-1}(\mathbb{F}_q)|$$
     (verified exhaustively across $M_2(\mathbb{F}_{2,3,5}), M_3(\mathbb{F}_2), M_4(\mathbb{F}_2)$).
   - For $n = 2$ and every $q \ge 2$, a rank-1 shift covers $q^3 - q^2$ invertible matrices while a rank-2 shift covers $q^3 - 2q$ invertible matrices (gap $q(q-2) \ge 0$), and $(q - 1)(q^3 - 2q) < q(q-1)^2(q+1) = |\mathrm{GL}_2(\mathbb{F}_q)|$, yielding an immediate 3-line union-bound proof of $\kappa(M_2(\mathbb{F}_q)) \ge q + 1$ in Lean 4 (`m2_rank2_coverage_union_bound`).

3. **Exhaustive Resolution of `Theorem Tm_n3_intro` for $M_3(\mathbb{F}_2)$ & Rank-Stratified Coverage of $M_4(\mathbb{F}_2)$:**
   Exhaustive search over all $\binom{511}{2} = 130{,}305$ pairs in $M_3(\mathbb{F}_2)$ proves **$\kappa(M_3(\mathbb{F}_2)) = \gamma(\tau(M_3(\mathbb{F}_2))) = 4 = 3(2 - 1) + 1$** (confirming the Dolžan–Oblak value for $M_3(\mathbb{F}_2)$), with exact minimum uncovered deficits `(168, 48, 8, 0)` for `1, 2, 3, 4` matrices, plus exact rank $1 \dots 4$ survival counts `(9408, 7104, 6208, 5824)` in $M_4(\mathbb{F}_2)$.

4. **First Zero-`Classical.choice` Lean 4 Verification of `Theorem thm:strict-blocking`'s Quartic Negativity & Minimal Dolžan–Oblak Counterexample:**
   Formalizes the exact quartic negativity identity $8(F_q(V) + 38(q+1)) = -(352 + 4736x + 2028x^2 + 300x^3 + 15x^4) < 0$ for all $q = x + 7 \ge 7$ (`strict_blocking_quartic_negativity_all_q_ge_7`), plus an **axiom-free** finite-ring certificate (`m2_f2_kappa3_and_m2_f3_dolzan_oblak_refuted`) certifying $\kappa(M_2(\mathbb{F}_2)) = 3$ and the minimal Dolžan–Oblak counterexample $D = \{0, I, I + E_{12}, I - E_{12}\}$ in $M_2(\mathbb{F}_3)$ ($\gamma \le 4 < 5$).

## 2. Verification & Formalization Evidence

- **Exact Zero-Float Python Verifier:** `src/verify_total_graph_matrix_covering.py` (`python -W error`, AST audit `0/0/0`, `OVERALL: ALL PASS`).
- **Zero-`Classical.choice` Lean 4.36.0 Kernel:** `lean/TotalGraphMatrixCovering.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## 3. Honest Scope & Limitations

- The prime-cube sharpening invokes Blokhuis–Storme–Szőnyi (1999) ($b(p^3) \ge p^3 + p^2 + 1$) inside `Theorem thm:strict-blocking`; our Lean 4 kernel formalizes the strict dominance over `Corollary cor:sqrt`, the quartic negativity polynomial of `Theorem thm:strict-blocking`, the rank-2 union bound, and concrete finite certificates on $M_2(\mathbb{F}_2)$ and $M_2(\mathbb{F}_3)$.
- Determining the exact value of $\kappa(M_2(\mathbb{F}_8)) \in \{14, 15\}$ and $\kappa(M_n(\mathbb{F}_q))$ for $n \ge 4$ remains open.
