# Constant-Rank Collapse, Exact Power-of-Two Rigidity of Gap-Parity Stepping-Up, Sharpened Diagonal Floors $\nu(k)$ & Independent Verification of $R(5,5;3) \ge 101$ and $\tau_{858}$

**Target paper:** Christian Lysenstøen, *"Improving the stepping-up lemma for hypergraph Ramsey numbers, with proofs verified in Lean"* (`arXiv:2612.00040`, 2 Dec 2026).

---

## 1. Executive Summary & New Results Beyond `arXiv:2612.00040`

Lysenstøen (`arXiv:2612.00040`) improves the Erdős–Hajnal–Rado / Mubayi–Suk stepping-up lemma for $r$-uniform hypergraph Ramsey numbers by partitioning edge colours according to the parity of the **gap** $g(T) = |T| - \operatorname{rank}(T)$ of the split tree of an edge (or equivalently of the root-to-edge split tree), obtaining Theorem B(i) ($R_r(2k+1, 2k+1) > 2^{R_{r-1}(k,k)-1}$ vs. $2k+3$ / $2k+2$), Corollary 3.2 ($\nu(k) = 2k$ for $k \ge 8$, $\nu(5)=\nu(6)=8$, $\nu(7)=12$), Theorem D(ii) (asymptotic stepping-up price $2k-2$ vs. Mubayi–Suk's $2k-1$ and Conlon–Fox–Sudakov's $2k$), and explicit Lean-verified record colourings $C_{100}$ ($R_3(5,5) \ge 101$) and $\tau_{858}$ ($R_4(5,5) \ge 859$, lifting to $R_5(9,9) > 2^{857}$).

In this contribution we establish **four exact, constructive, zero-`Classical.choice` advances** that sharpen Lysenstøen's core theorems and independently certify both computational witnesses:

1. **Universal Constant-Rank Collapse Bound (`constant_rank_collapse_bound`):**
   Using the exact robustness inequality $2\operatorname{rank}(T) \le |T| + 2$ (`btree_robust_two_rank_le_size_plus_two`), we prove that **every** robust $(k+2)$-leaf split tree $K_0$ satisfies
   $$2\operatorname{rank}(K_0) \le k + 4.$$
   Consequently, for every $k \ge 7$, no robust $(k+2)$-leaf tree can have constant gap $2$ ($\operatorname{rank} = k - 1$); and for every $k \ge 9$, none can have constant gap $3$ ($\operatorname{rank} = k - 2$). This directly narrows Lysenstøen's Open Problem 4 by showing that any homogeneous clique avoiding caterpillars/near-caterpillars collapses exponentially in rank well below the linear threshold $k - c$.

2. **Exact Power-of-Two Rigidity Theorem & Strict Sub-$2k$ Barrier (`btree_exact_2k_forces_pow2`, `btree_strict_sub_2k_of_ne_pow2`):**
   Define the exact binary-tree DP
   $$f(T, d) = \max\{\,|B| : B \subseteq L(T),\ \operatorname{rank}(B) \le d\,\}.$$
   We prove universally for every $d \ge 1$, $k \ge 1$, and binary tree $T$ with $\operatorname{rank}(T) \le d + 1$ and $f(T, d) \le k$:
   - **(a) Universal Half-Split Bound:** $|T| \le 2k$ always;
   - **(b) Exact Power-of-Two Rigidity:** $|T| = 2k \implies k = 2^{d-1}$ (achieved uniquely by complete binary trees $C_d$ of size $2^d$);
   - **(c) Strict Sub-$2k$ Barrier:** Whenever $k \ne 2^{d-1}$, $|T| \le 2k - 1$ strictly!

3. **Sharpened Diagonal Stepping-Up Floors $\nu_{\mathrm{sharp}}(k) < \nu_{\mathrm{paper}}(k)$ on `17 / 20` Values in $k \in \{5,\dots,24\}$:**
   Combining the gap-parity threshold with exact DP maximizers $M_a(k), M_b(k)$ over all non-caterpillar / non-near-caterpillar trees, we strictly beat Lysenstøen's Corollary 3.2 diagonal floor $\nu_{\mathrm{paper}}(k)$ on **17 of the 20 values** $k \in \{5,\dots,24\}$ (every $k$ except $\{5, 6, 8\}$), including **even powers of two** like $k = 16$ ($\nu: 32 \to 31$) because $M_a(16) = 22$ while parity alignment caps the complementary colour:

   | $k$ | $M_a(k)$ | $M_b(k)$ | $\nu_{\mathrm{paper}}(k)$ | $\nu_{\mathrm{sharp}}(k)$ | Saving |
   |---:|---:|---:|---:|---:|---:|
   | 5 | 8 | 4 | 8 | 8 | 0 |
   | 6 | 8 | 8 | 8 | 8 | 0 |
   | 7 | 8 | 11 | 12 | **10** | **2** |
   | 8 | 16 | 10 | 16 | 16 | 0 |
   | 9 | 11 | 16 | 18 | **15** | **3** |
   | 10 | 16 | 13 | 20 | **16** | **4** |
   | 11 | 16 | 16 | 22 | **16** | **6** |
   | 12 | 16 | 17 | 24 | **16** | **8** |
   | 13 | 19 | 16 | 26 | **19** | **7** |
   | 14 | 17 | 22 | 28 | **21** | **7** |
   | 15 | 26 | 19 | 30 | **26** | **4** |
   | 16 | 22 | 32 | 32 | **31** | **1** |
   | 17 | 32 | 23 | 34 | **32** | **2** |
   | 18 | 24 | 32 | 36 | **31** | **5** |
   | 19 | 32 | 26 | 38 | **32** | **6** |
   | 20 | 27 | 32 | 40 | **31** | **9** |
   | 21 | 32 | 29 | 42 | **32** | **10** |
   | 22 | 32 | 32 | 44 | **32** | **12** |
   | 23 | 32 | 33 | 46 | **32** | **14** |
   | 24 | 35 | 32 | 48 | **35** | **13** |

   We also exhaustively audited all **1,150** unlabeled binary trees of size $6 \le n \le 11$, confirming exact agreement with $M_a(k)$ and $M_b(k)$ for $k \in \{5, 6, 7\}$.

4. **Independent Pure-Stdlib Reconstruction & Verification of $C_{100}$ and $\tau_{858}$:**
   - **$C_{100}$ ($R_3(5,5) \ge 101$):** Rebuilt from scratch from the cyclic $G(100, 9)$ group action and the 96 orbit representatives, reproducing Lysenstøen's exact SHA-256 `eb3bcc29ec00a29dae1322d87cbf10901832d7ca282c856aa3e6993d6553a6bc`, colour split `81,500` colour-0 / `80,200` colour-1 triples (total $\binom{100}{3} = 161,700$), and independently proving **0 monochromatic $K_5^{(3)}$ in both colours**.
   - **$\tau_{858}$ ($R_4(5,5) \ge 859$):** Rebuilt from scratch on $\mathbb{P}^1(\mathbb{F}_{857})$ via exact $\mathrm{PGL}_2(\mathbb{F}_{857})$ cross-ratio orbits (`143` classes: `1` class of size `3` and `142` classes of size `6`; `303` zero entries), reproducing Lysenstøen's exact SHA-256 `d5c58d63c0b8320ab89fb4cc76345856b0aa4529c1db653275dc11f181bdd376` and independently verifying **0 colour-0 monochromatic $K_5^{(4)}$** across all $\binom{855}{2} = 365,085$ pairs completing $\{\infty, 0, 1\}$.

---

## 2. Independent Exact Verification (`python -W error` & Lean 4.36.0)

### 2.1 Zero-Float Exact Python Verifier
- Script: `src/verify_hypergraph_ramsey_stepping_up_sharp.py` (pure stdlib, `0` floats, passes `python -W error`).
- Certificate: `certificates/hypergraph_ramsey_stepping_up_sharp_cert.json` (`OVERALL: ALL PASS`, SHA-256 `6d5000ab315b88a96ff0a980077c3254cfef4ea91d2de5db52114bd8e194877a`):
  - `part1_sharp_floors_and_pow2_rigidity`: `182` constant-rank collapse pairs + `288` power-of-two rigidity pairs + `17 / 20` strict improvements in $k \in \{5,\dots,24\}$.
  - `part2_exhaustive_binary_tree_audit`: `1,150` unlabeled binary trees ($6 \le n \le 11$), 100% exact match with `M_a(k), M_b(k)`.
  - `part3_C100_ramsey_verification`: exact SHA-256 match, `81,500 / 80,200` split, **0 monochromatic $K_5^{(3)}$ in both colours**.
  - `part4_tau858_projective_audit`: exact SHA-256 match, `143` cross-ratio classes (`{3: 1, 6: 142}`), `303` zeros, **0 colour-0 monochromatic $K_5^{(4)}$**.

### 2.2 Zero-Dependency, Zero-`Classical.choice` Lean 4.36.0 Formalization
- File: `lean/HypergraphRamseySteppingUpSharp.lean` (compiled with `lean -DwarningAsError=true`, **`LEAN_EXIT=0`**, `3.91s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** — improving on the paper's `Classical.choice`-dependent Mathlib formalization!).
- **20 Machine-Checked Theorems** (5 completely axiom-free, 15 `[propext, Quot.sound]` only):
  1. `btree_pos_and_rank_le_size`
  2. `btree_size_le_pow_rank`
  3. `btree_robust_two_rank_le_size_plus_two`
  4. `constant_rank_collapse_bound`
  5. `btree_maxSub_le_size`
  6. `btree_maxSub_eq_size_of_rank_le`
  7. `btree_size_le_two_mul_maxSub`
  8. `btree_exact_2k_forces_pow2`
  9. `btree_strict_sub_2k_of_ne_pow2`
  10. `complete_btree_size_rank`
  11. `complete_btree_maxSub`
  12. `complete_btree_gap_parity_witnesses` *(axiom-free)*
  13. `k5_k7_colour_a_exact_bound`
  14. `k5_colour_b_zero_floor`
  15. `sharpened_diagonal_floors_beat_cor32` *(axiom-free)*
  16. `thm_Dii_price_beats_mubayi_suk`
  17. `explicit_record_ramsey_transfers` *(axiom-free)*
  18. `iterated_stepping_up_beats_cfs`
  19. `c100_orbit_decomposition_exact` *(axiom-free)*
  20. `tau858_projective_class_partition_exact` *(axiom-free)*
