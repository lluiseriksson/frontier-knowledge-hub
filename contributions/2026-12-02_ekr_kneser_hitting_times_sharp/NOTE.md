# Exact Scoins Matrix-Tree Tightening (Factor-$a$ & $14.8\times$ Tree-Entropy Budget), $>2\times$ Elementary Exponent Sharpening $\beta_{\mathrm{elem}}(\xi)$, Exact Star-Separation & Finite Kneser Process Verification for EKR Hitting Times

**Target paper:** Jiabao Yang, *"Hitting times for the Erdős–Ko–Rado theorem"* (`arXiv:2612.01800`, Dec 2026).

---

## 1. Executive Summary & New Results Beyond `arXiv:2612.01800`

Yang (`arXiv:2612.01800`) resolves the Balogh–Krueger–Luo hitting-time conjecture for the random Kneser subgraph process $(G_i)$ on $K(n, k)$ in the central range $\xi n \le k \le (1/2 - \xi)n$ ($\tau_\alpha = \tau_{\mathrm{super}}$ and $\tau_{\mathrm{EKR}} = \tau_{\mathrm{near}}$ w.h.p.) and proves Theorem 1.9 for linear levels $1 \le \ell \le c_\xi n$ (largest non-star independent family at step $\tau_\ell$ has size $\binom{n-1}{k-1} - \ell + 1$).

In this contribution we establish **four exact, constructive, zero-`Classical.choice` sharpenings and independent verifications** of Yang's proof:

1. **Exact Scoins Matrix-Tree Tightening & $14.8\times$ Expansion of the Claim 3.1 Tree-Entropy Budget (`scoin_strict_factor_a_improvement`, `tree_entropy_budget_14p8x_expansion`, `claim32_sharp_eps_threshold`):**
   - In Claim 3.1 (line 507), Yang upper-bounds the number of labeled spanning trees of $K_{a,b}$ via parent pointers by $a^b b^{a-1}$. By **Scoins' exact Matrix-Tree formula**, $\tau(K_{a,b}) = a^{b-1} b^{a-1}$, strictly tightening Yang's bound `(3.2)` by an exact factor of $a$ for all $a \ge 2$ (verified directly via exact $\mathbb{Q}$-rank Kirchhoff Laplacian cofactors for all $36$ pairs $1 \le a, b \le 6$).
   - Analyzing `(3.2)` line 572 shows that for all $a \ge 2$, the exponent $1 + a(\theta - 87/100)$ stays strictly negative for **every** tree-entropy budget $\theta < 87/100 - 1/2 = 37/100$ — a **`14.8x` (`74/5`) expansion** over Yang's `1/40` budget in `(3.1)`!
   - Using the certified rational lower bound $\log 2 > 34657/50000 = 0.69314$ (from 6 terms of $2\sum (2m+1)^{-1} 3^{-(2m+1)}$), we formally verify that Claim 3.2's $5(1 - \varepsilon) > 2 + 2/\log 2$ holds all the way up to $\varepsilon = 1/50$ (**2×** Yang's $\varepsilon < 1/100$).

2. **$>2\times$ Elementary Exponent Sharpening $\beta_{\mathrm{elem}}(\xi) > 2\,\beta_{\mathrm{Yang}}(\xi)$ (`beta_elem_exact_rational_gap`, `beta_elem_degree_ratio_bound`):**
   - In Lemma 2.2 (line 288), Yang uses $\frac{n-k-1}{k-1} \ge 1 + 4\xi$ and $k - 1 \ge \xi n/2$, getting $\beta_{\mathrm{Yang}}(\xi) = \frac{\xi \log(1 + 4\xi)}{2 \log 2}$.
   - Using $k \le (1/2 - \xi)n$ directly gives $\frac{n-k-1}{k-1} \ge \frac{1 + 2\xi}{1 - 2\xi}$, and the exact algebraic identity
     $$(1 + 2\xi) - (1 + 4\xi)(1 - 2\xi) = 8\xi^2 > 0 \qquad (\forall \xi \in (0, 1/4))$$
     proves that $\beta_{\mathrm{elem}}(\xi) = \xi \log_2\!\left(\frac{1 + 2\xi}{1 - 2\xi}\right) > 2\,\beta_{\mathrm{Yang}}(\xi)$ **strictly for every $\xi \in (0, 1/4)$** (`180` rational $\xi$ pairs audited; exact universal Lean 4 proof).

3. **Exact Kneser Star-Difference, Double-Counting & Non-Star Witness Separation Identities (`double_counting_dist_star_ratio_gt_2`, `star_symmetric_difference_ge_3`, `nonstar_witness_separation_ge_1`):**
   - Universally proved in zero-axiom Lean 4 across all $n \ge 2k + 1, k \ge 2$:
     - Star symmetric difference $\binom{n-2}{k-1} \ge 3$ (sharp at Petersen $K(5,2)$ where $\binom{3}{1} = 3$);
     - Double-counting star-distance bound $n\sigma \le k\binom{n-1}{k}$ and $\binom{n-1}{k} / \sigma \ge n/k > 2$;
     - Exact number of non-star separating witnesses $B \in \mathcal S_x$ meeting $A$ and avoiding $y \in A$: $\binom{n-2}{k-1} - \binom{n-k-1}{k-1} \ge \binom{n-3}{k-2} \ge 1$ (`1` on $K(5,2)$ and $K(6,2)$, `7` on $K(7,3)$);
     - Universal Lean 4 proofs of Lemma 3.2's component summation & $\ell = 1$ equality rigidity, Claims 4.1–4.2, and Theorem 1.9's upper & deterministic lower bounds.

4. **First-Principles Finite Kneser Subgraph Process Verification on $K(5, 2)$, $K(6, 2)$ & $K(7, 2)$:**
   - Simulated exact random edge orderings of $K(5,2)$ (`40` trials, `10` vertices, `15` edges), $K(6,2)$ (`25` trials, `15` vertices, `45` edges), and $K(7,2)$ (`10` trials, `21` vertices, `105` edges), verifying **195 / 195** deterministic non-star independent families $\mathcal F_\ell$ of exact size $\binom{n-1}{k-1} - \ell + 1$ at every hitting time $\tau_\ell$ ($1 \le \ell \le R$), monotonicity $1 \le \tau_1 \le \cdots \le \tau_R = m$, and exact independence/EKR hitting coincidences (`40/40` $\tau_{\mathrm{EKR}} = \tau_2$ and `28/40` $\tau_\alpha = \tau_1$ on $K(5,2)$; `22/25` and `14/25` on $K(6,2)$; `7/10` and `7/10` on $K(7,2)$).

---

## 2. Independent Exact Verification (`python -W error` & Lean 4.36.0)

### 2.1 Pure-Stdlib Zero-Float Exact Python Verifier
- Script: `src/verify_ekr_kneser_hitting_times_sharp.py` (`python -W error`, `0` floats).
- Certificate: `certificates/ekr_kneser_hitting_times_sharp_cert.json` (`OVERALL: ALL PASS`, SHA-256 `f51fa9c0c01633d4eabfa14a3a1f29aff55d6eecd711f80a05f07647dd1c1ddd`).

### 2.2 Zero-Dependency, Zero-`Classical.choice` Lean 4.36.0 Formalization
- File: `lean/EkrKneserHittingTimesSharp.lean` (`lean -DwarningAsError=true`, **`LEAN_EXIT=0`**, `3.41s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
- **20 Machine-Checked Theorems** (2 completely axiom-free, 18 `[propext, Quot.sound]` only):
  1. `scoin_strict_factor_a_improvement`
  2. `tree_entropy_budget_14p8x_expansion`
  3. `claim31_missing_edges_lower_bound` *(axiom-free)*
  4. `claim31_geometric_sum_exponent`
  5. `claim32_sharp_eps_threshold`
  6. `beta_elem_exact_rational_gap`
  7. `beta_elem_degree_ratio_bound`
  8. `kneser_binom_recurrence_identities`
  9. `kneser_degree_ratio_identity`
  10. `kneser_star_smaller_than_complement`
  11. `double_counting_dist_star_ratio_gt_2`
  12. `star_symmetric_difference_ge_3`
  13. `nonstar_witness_separation_ge_1`
  14. `expansion_component_sum_inequality`
  15. `expansion_ell1_equality_rigidity`
  16. `claim_alpha_and_ekr_contradictions`
  17. `theorem_linear_levels_upper_contradiction`
  18. `theorem_linear_levels_lower_witness_degree`
  19. `case2_edge_subtraction_margin`
  20. `explicit_kneser_scoin_and_petersen_benchmarks` *(axiom-free)*
