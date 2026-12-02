# Sharp Extremal Bounds, Exact Small Values, $2\times$ Lower-Bound Constructions, and $4.6\times$ Exponent Sharpening for 2-Weakly Compatible Split Systems

- **Contribution:** `#306` (`Sweep #325`, `OPP-2026-12-02-352`)
- **Source Paper:** Pei Wu, *"A Near-Quadratic Upper Bound for 2-Weakly Compatible Split Systems"*, [`arXiv:2612.01710`](https://arxiv.org/abs/2612.01710)
- **Date:** `2026-12-02`
- **Artifacts:**
  - Zero-float verifier: [`src/verify_two_weakly_compatible_splits_sharp.py`](src/verify_two_weakly_compatible_splits_sharp.py) (`OVERALL: ALL PASS`, SHA-256 `c783a10a82560e8d0307272110309712e5c7706154149baf5a311b947910d02b`)
  - Certificate: [`certificates/two_weakly_compatible_splits_sharp_cert.json`](certificates/two_weakly_compatible_splits_sharp_cert.json)
  - Lean 4.36.0 proof: [`lean/TwoWeaklyCompatibleSplitsSharp.lean`](lean/TwoWeaklyCompatibleSplitsSharp.lean) (`20/20` theorems, `-DwarningAsError=true`, `LEAN_EXIT=0` in `5.32s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** — `2` axiom-free, `4` `[propext]`-only)

---

## 1. Executive Summary of Five Major Upgrades over `arXiv:2612.01710`

Pei Wu (`arXiv:2612.01710`) proves $M(n) \le n^2 \exp\bigl(B (\log\log n)^2\bigr)$ for 2-weakly compatible ($F_2$-free) split systems using an $F_1$-free black-box bound $M_1(n) < 2(n+1)^2$ (via $f(m) \le 3m - 5$ in Appendix A), a packing lemma at scale $\rho \sim n^{-1/20}$, and the circular lower bound $M(n) \ge \binom{n}{2}$.

We strictly sharpen **every component** of the paper — both upper and lower bounds, both extremal constants and analytic exponents:

1. **Exact Formula $f(m) = 2m - 2$ for ALL $m \ge 3$ (Sharpening Proposition A.4 & Lemma A.5 from $3m - 5$ to Exact Optimality!):**
   - **Sharpened Lemma A.3 Step 1 & Proposition A.4 (`R_free_incompatible_at_most_two_nonempty`, `QaQb_free_derivative_step_recurrence`):** Any $R$-free split system $\mathcal{U}$ containing an incompatible pair has at most 3 splits, **one of which MUST be $\varnothing \mid Z$**. Because Proposition A.4 chooses $x \in Y$ with $x \mid Z \notin \mathcal{T}$, we have $\varnothing \mid Z \notin \mathcal{U} = \partial_x \mathcal{T}$. Thus **already at $|\mathcal{U}| \ge 3$** (not $|\mathcal{U}| \ge 4$!), $\mathcal{U}$ is compatible and linear, giving a 3-chain $P_1 \subsetneq P_2 \subsetneq P_3$ and Wu's element $x' \in B$ with **$|\partial_{x'} \mathcal{T}| \le 2$** (instead of $\le 3$!). Hence $f(m) \le 2m - 2$ for ALL $m \ge 3$.
   - **Exact Matching Construction (`explicit_2m_minus_2_card_and_distinct`, `explicit_2m_minus_2_avoids_Qb`, `explicit_2m_minus_2_avoids_Qa`):** Lifting the $m - 1$ chain prefixes $\{1,\dots,k\}$ ($0 \le k \le m - 2$) both with and without $0$ gives $2m - 2$ pairwise distinct splits that avoid both $Q_b$ (never isolating $c$ on $a < b < c < d$) and all 4 orientations of $Q_a$ (never producing $\{a,c\} \mid \{b,d\}$) for EVERY $m \ge 3$. Thus **$f(m) = 2m - 2$ EXACTLY** (verified exhaustively for $m = 3, 4, 5$ and verified $\{Q_a, Q_b\}$-free for $m = 3..11$).

2. **Exact Base $M_1(5) = 13$ & Sharp Quadratic Bound $M_1(n) \le n^2 - 3n + 3 < n^2$ (Cutting Theorem 2's $C = 2$ in Half to $C = 1$):**
   - On $n = 5$, $F_1$-freeness on size-2 splits is $K_{1,4}$-freeness on $K_5$ ($\Delta \le 3 \implies e \le \lfloor 15/2 \rfloor = 7$, attained by $K_5 \setminus \{01, 04, 23\}$), giving **$M_1(5) = 1 + 5 + 7 = 13$ EXACTLY** (`M1_base_n5_exact_13`).
   - Combining $M_1(5) = 13$ with $M_1(n + 1) \le M_1(n) + f(n) = M_1(n) + 2n - 2$ yields
     $$M_1(n) \le n^2 - 3n + 3 < n^2 \qquad \forall n \ge 5$$
     (`M1_sharp_quadratic_bound_all_n`, `M1_strictly_improves_wu_bound`), cutting Wu's leading coefficient from $3/2$ to **$1$** and constant $C$ from $2$ to **$1$**.

3. **Strict $2\times$ Lower-Bound Upgrade for $M(n)$: $M(n) \ge (n - 1)^2$ for ALL $n \ge 6$, Exact $M(6) = 28$, and Exact 3-Uniform Characterization (`73` Splits on `[9]`):**
   - **Inertness of Size-$\le 2$ Splits (`split_restrict_size_le`):** Because every split in $F_2$ is $3 \mid 3$ on 6 elements, no split of size $\le 2$ can ever participate in an $F_2$ witness.
   - **Universal $(n - 1)^2$ Construction (`F2_free_size_le_2_plus_circular_count`, `F2_free_circular_avoids_weak_compat`):** Taking all $1 + n + \binom{n}{2}$ splits of size $\le 2$ together with all $\binom{n}{2} - 2n$ circular splits of size $\ge 3$ gives an explicit $F_2$-free split system of size
     $$M(n) \ge (n - 1)^2 \qquad \forall n \ge 6,$$
     **doubling** Wu's circular lower bound $\binom{n}{2}$!
   - **Exact $M(6) = 28$ (`M_6_exact_28_pair_hitting`):** Exhaustive 10-bit audit over the 10 size-3 splits of $[6]$ proves max size-3 subset avoiding all 15 pair-4-tuples is `6` (witness `[11, 13, 14, 19, 21, 22]`), hence **$M(6) = 22 + 6 = 28$**.
   - **Exact 3-Uniform Characterization & 3-Partite Cyclic Latin-Square Family (`tripartite_latin_k3_gives_73_splits`):** A 3-uniform hypergraph $\mathcal{H} \subseteq \binom{[n]}{3}$ is $F_2$-free as splits **if and only if** it has pair codegree $\le 3$ **and** is $K_4^{(3)}$-free (no tetrahedron). Taking $\{(0,x), (1,y), (2,(x+y+c)\bmod k)\}$ ($c \in \{0,1,2\}$) on $n = 3k \ge 9$ is automatically $K_4^{(3)}$-free (3-partite pigeonhole) with codegree $\le 3$, yielding $\frac{5}{6} n^2 + \frac{1}{2} n + 1$ $F_2$-free splits — at $n = 9$ this gives **`73` splits** (strictly beating BOTH circular `36` and `(9-1)^2 = 64`!).

4. **$12\times$ Packing Constant Reduction & $4.6\times$ Exponent Constant Reduction in Theorem 1 ($B_{\mathrm{Wu}} \approx 38.99 \longrightarrow B^* \approx 8.49 < 9$):**
   - **Sharp Sampling (`sharp_sampling_union_bound_4rho`):** Choosing $m = \lceil 4\rho^{-1} \log K \rceil$ (half of Wu's $\lceil 8\rho^{-1}\log(2K) \rceil$) already achieves union bound $2\binom{K}{2} K^{-2} = (K-1)/K < 1$ for all $K \ge 2$; combined with $C = 1$, this cuts the packing constant in Step 2 from $100 C = 200$ down to **$16 + \varepsilon$** ($>12\times$ tighter!).
   - **Optimal Contraction Exponent (`optimal_contraction_exponent_9_vs_20`):** The singleton-deletion condition $16\binom{K}{4} \le \rho n / 2$ with $K = \Theta(\rho^{-2}(\log n)^2)$ scales as $\rho^{-8}(\log n)^8 \ll \rho n \iff \rho^9 \gg n^{-1}(\log n)^8$, upgrading Wu's $\rho \sim n^{-1/20}$ ($\theta = 19/20$) to **$\theta = 8/9 + \varepsilon$**!
   - **Exact Step-4 Product Evaluation (`exact_recursion_product_factor2_recovery`, `sharp_B_constant_4p6x_improvement`):** Wu's bound $\prod_{j=0}^{J-1} (\theta^j \log n)^2 \le ((\log n)^2)^J$ loses an exact **factor of 2**; summing $\sum_{j=0}^{J-1} (2 L - 2 j c) = 2 J L - J(J-1) c$ halves the exponent to $\frac{1}{\log(1/\theta)} (\log\log n)^2$. Together with $\theta \to 8/9^+$, this slashes the exponent constant $B$ in $M(n) \le n^2 \exp\bigl(B (\log\log n)^2\bigr)$ from
     $$B_{\mathrm{Wu}} = \frac{2}{\log(20/19)} \approx 38.99 \quad \longrightarrow \quad B^* = \frac{1}{\log(9/8)} \approx \mathbf{8.49} < 9$$
     (a **$4.59\times$ reduction**, certified via exact integer powers $(9/8)^9 > 272/100 > e > 271/100 > (20/19)^{19}$!).

5. **Formalization of Core Combinatorial Lemmas:** Also formally certifies Corollary 4's summation-by-parts identity (`small_ball_summation_by_parts_identity`), Lemma 3's $3r$ bound (`small_sides_lemma_3r_bound`), and Lemma 5's anchor pigeonhole (`balanced_ball_anchor_pigeonhole`).
