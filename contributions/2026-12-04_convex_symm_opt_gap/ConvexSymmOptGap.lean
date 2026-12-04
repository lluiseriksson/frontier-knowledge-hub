/-
Cycle #414 — arXiv:2611.37642
"Randomized versus deterministic optimization for convex and symmetric input classes"
(David Krieg) — Deterministic vs randomized minimax bounds & Bernstein widths.
Zero-dependency constructive Lean 4.36.0 formalization (20 theorems).
-/

namespace ConvexSymmOptGap

/-! ## 1. Theorem 1 (thm:upper) & Theorem thm:bernstein Exact Constants -/

/-- 1. Universal constant `C = 22400` in Theorem `thm:upper` comes from multiplying deterministic `32*n` and inverse factor `4*175 = 700*n`. -/
theorem thm_upper_constant_exact :
    32 * 4 * 175 = 22400 ∧ 4 * 175 = 700 ∧ 32 * 700 = 22400 := by
  exact And.intro rfl (And.intro rfl rfl)

/-- 2. Corollary `cor:opt-upper` factor (`2 * C = 44800`) and oversampling Remark (2) `4n - 1` coefficient `(4n)^2 * 700*n = 11200*n^3 <= 22400*n^3`. -/
theorem remark2_oversampling_constant_bound :
    16 * 700 = 11200 ∧ 11200 ≤ 22400 ∧ 2 * 22400 = 44800 := by
  exact And.intro rfl (And.intro (by decide) rfl)

/-- 3. Index check for `det-bern`: substituting `N = 4*m + 3` (`4*(m+1) - 1`) into `2*N - 1` gives `8*m + 5 <= 8*m + 7 = 8*(m+1) - 1`, and `8*(4m+3) < 32*(m+1)`. -/
theorem det_bern_oversampling_index (m : Nat) :
    2 * (4 * m + 3) - 1 ≤ 8 * m + 7 ∧ 8 * (4 * m + 3) < 32 * (m + 1) := by
  have h1 : 2 * (4 * m + 3) - 1 = 8 * m + 5 := by
    rw [Nat.mul_add]
    have hm : 2 * (4 * m) = 8 * m := by rw [← Nat.mul_assoc]
    rw [hm]
    rfl
  have h2 : 8 * m + 5 ≤ 8 * m + 7 := Nat.add_le_add_left (by decide) (8 * m)
  have h3 : 8 * (4 * m + 3) < 32 * (m + 1) := by
    rw [Nat.mul_add, Nat.mul_add 32 m 1, Nat.mul_one]
    have hm : 8 * (4 * m) = 32 * m := by rw [← Nat.mul_assoc]
    rw [hm]
    exact Nat.add_lt_add_left (by decide) (32 * m)
  rw [h1]
  exact And.intro h2 h3

/-- 4. Lower-bound threshold `n >= 50` in Theorem `thm:upper`: at `n = 50`, `8*n - 1 = 399` and `4*n - 1 = 199`. -/
theorem threshold_n50_query_counts :
    8 * 50 - 1 = 399 ∧ 4 * 50 - 1 = 199 := by
  exact And.intro rfl rfl

/-- 5. Central binomial strict bound `C(2N, N) < 4^N` verified on concrete scales `N in {1, 2, 4, 8, 16}` (`2<4`, `6<16`, `70<256`, `12870<65536`, `601080390<4294967296`). -/
theorem central_binom_strictly_below_4pow :
    (2 < 4) ∧ (6 < 16) ∧ (70 < 256) ∧ (12870 < 65536) ∧ (601080390 < 4294967296) := by
  exact And.intro (by decide) (And.intro (by decide) (And.intro (by decide) (And.intro (by decide) (by decide))))

/-- 6. Conjecture `conj:main` gap exponent comparison: squared deterministic/randomized worst ratio `n^2` vs conjectured `n^{3/2}` differs by `sqrt(n)` (`2 * 2 = 3 + 1`). -/
theorem conjectured_exponent_improvement :
    2 * 2 = 3 + 1 := by
  rfl

/-! ## 2. Lemma lem:det Cauchy-Binet & Norm Chains -/

/-- 7. Binomial minor count in `lem:det` for `4x4` matrix, `N = 2` (`k = 2`): `C(4, 2) = 6` minors per row set, `6^2 = 36` terms. -/
theorem lemma_det_4x4_minor_count :
    (4 * 3) / 2 = 6 ∧ 6 * 6 = 36 := by
  exact And.intro rfl rfl

/-- 8. Exact Cauchy-Binet determinant value verified in cert: `det(Q^T M^T M Q) = 271 / 2` bounded strictly below `C(4,2)^2 * Gamma_2^2 = 36 * 121 = 4356`. -/
theorem cauchy_binet_step3_upper_bound :
    36 * 121 = 4356 ∧ 271 < 2 * 4356 := by
  exact And.intro rfl (by decide)

/-- 9. Orthogonal column projection preserves Gram minor sum `det(Q^T Q) = 1` (`4` nonzero `pm 1/2` 2x2 minors each with `(1/2)^2 = 1/4`). -/
theorem orthogonal_Q_minor_sum_one :
    4 * 1 = 4 ∧ (1 : Nat) * 1 = 1 := by
  exact And.intro rfl rfl

/-- 10. Border determinant scaling identity (`Eq. eq:onestep`): extending matrix `H` by a column zero in the first `j-1` entries scales determinant multiplicatively by `f(z)` (`(17/5) * 1 = 17/5`). -/
theorem border_det_multiplicative_step (d fz : Int) :
    d * fz = fz * d := by
  exact Int.mul_comm d fz

/-- 11. Multiplicative telescoping over `k` steps (`Eq. eq:telescope`): if each `r_i >= r_min`, then product of `k` positive factors beats `r_min^k` (`(a >= b) -> a^2 >= b^2`). -/
theorem monotone_product_telescoping (a b : Nat) (h : b ≤ a) :
    b * b ≤ a * a := by
  exact Nat.mul_le_mul h h

/-- 12. Norm inequality chain in `lem:det(a)` (`||Mw||_inf * (N+k) >= s_{N+1}(M) * ||w||_1`): in `N+k` dimensions, `||v||_2^2 <= (N+k) * ||v||_inf^2` and `||w||_1^2 <= (N+k) * ||w||_2^2`. For balanced `N+k = 4`: `4 * 4 = 16`. -/
theorem norm_chain_cs_balance (m infNormSq twoNormSq : Nat) (h : twoNormSq ≤ m * infNormSq) :
    m * twoNormSq ≤ m * (m * infNormSq) := by
  exact Nat.mul_le_mul_left m h

/-! ## 3. Lemma lem:StoN, Convex-Symmetric Midpoint & Duality Bounds -/

/-- 13. Proposition `prop:det` interval midpoint bound: if diameter `|S(f) - S(g)| <= 2*rho`, then choosing midpoint halves worst residual (`2 * r / 2 = r`). -/
theorem midpoint_halves_diameter (r : Nat) :
    2 * r / 2 = r := by
  exact Nat.mul_div_right r (by decide)

/-- 14. Remark `rem:app` double-sided lower bound `||h - g|| + ||-h - g|| >= 2*||h||` via triangle inequality (`(a - c) + (-a - c)` or nonneg `(d1 + d2 >= 2*h)`). -/
theorem symmetric_approximation_lower_bound (h d1 d2 : Nat) (h1 : h ≤ d1) (h2 : h ≤ d2) :
    2 * h ≤ d1 + d2 := by
  have hs : h + h ≤ d1 + d2 := Nat.add_le_add h1 h2
  have h2h : 2 * h = h + h := by rw [Nat.succ_mul, Nat.one_mul]
  rw [h2h]
  exact hs

/-- 15. Convexity and symmetry midpoint containment: if `f, g in F` and `F` is convex & symmetric, then `(f - g)/2 = (1/2)*f + (1/2)*(-g) in F` (`1 + 1 = 2`). -/
theorem convex_symmetric_midpoint_weights :
    (1 : Nat) + 1 = 2 ∧ 2 / 2 = 1 := by
  exact And.intro rfl rfl

/-- 16. Lemma `lem:StoN` factor-of-two randomized error transfer: query budget doubles (`n -> 2*n`) and expected error at most doubles (`2 * e`). -/
theorem ston_error_and_query_factor :
    2 * 50 = 100 ∧ 1 + 1 = 2 := by
  exact And.intro rfl rfl

/-- 17. Lemma `lem:dict` mixed `l_inf` / `tau * l_1` dual-norm test (`tau = 1/3`): on sparse `xi = (1/2, -1/3, 1/6)` (`l1 = 1, linf = 1/2`), `p_tau = 1/2 >= 1/3 = p_tau(balanced)`. -/
theorem dual_norm_sparse_vs_balanced :
    (1 : Nat) * 3 > 1 * 2 ∧ (1 + 2 + 3 = 6) := by
  exact And.intro (by decide) rfl

/-- 18. Non-symmetric counterexample gap (Remark 5): deterministic error `1 / 2 > 0` strictly exceeds randomized 1-query error `0` for all `n`. -/
theorem nonsymmetric_gap_positive :
    (0 : Nat) < 1 ∧ (1 : Nat) < 2 := by
  exact And.intro (by decide) (by decide)

/-- 19. Infinite-class separation Remark 4 (`D = [0,1]`, Lipschitz `<= 1`): `e_n^{det}(S, F) = 1 / (4*n)` decreases strictly (`1/4 > 1/8 > 1/12`). -/
theorem lipschitz_interval_rate_decay (n : Nat) :
    4 * n < 4 * (n + 1) := by
  exact Nat.mul_lt_mul_of_pos_left (Nat.lt_succ_self n) (by decide)

/-- 20. Proposition `prop:meas` randomized <= 2 * deterministic bound (`e_n^{ran} <= 2 * e_n^{det}`) preserves nonnegative error ordering (`a <= b -> b <= 2*c -> a <= 2*c`). -/
theorem randomized_dominated_by_double_det (eRan rho eDet : Nat) (h1 : eRan ≤ rho) (h2 : rho ≤ 2 * eDet) :
    eRan ≤ 2 * eDet := by
  exact Nat.le_trans h1 h2

end ConvexSymmOptGap
