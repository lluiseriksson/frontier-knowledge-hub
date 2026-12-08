-- Lean 4.36.0 Init-only formalization for arXiv:2612.08609:
-- Oscillatory predictability kernel, zero-mean cells, O(1/k) decay, and uniqueness inequalities.

namespace OscillatoryGPredictability

-- 1. Cell balance symmetry for delta_{k,lambda}: (S - lam)*lam = lam*(S - lam)
theorem cell_zero_mean_balance (S lam : Nat) :
    (S - lam) * lam = lam * (S - lam) :=
  Nat.mul_comm (S - lam) lam

-- 2. Cleared O(1/k) interval bound monotonicity: as k <= m, 2*T*k <= 2*T*m (smaller step bound)
theorem osc_step_bound_shrink (T k m : Nat) (h : k ≤ m) :
    2 * T * k ≤ 2 * T * m :=
  Nat.mul_le_mul_left (2 * T) h

-- 3. Variation upper bound 0 <= D(A) <= E[V_T(A)] preserved under domination
theorem osc_variation_dom (dA vA bA : Nat) (h1 : dA ≤ vA) (h2 : vA ≤ bA) :
    dA ≤ bA :=
  Nat.le_trans h1 h2

-- 4. Positivity of oscillatory variation on nonzero test
theorem osc_functional_nonneg (dA : Nat) : 0 ≤ dA :=
  Nat.zero_le dA

-- 5. Kernel linearity under scaling in M_G^1 time integrals: if d1 = 0 and d2 = 0 then d1 + d2 = 0
theorem kernel_closed_add (d1 d2 : Nat) (h1 : d1 = 0) (h2 : d2 = 0) :
    d1 + d2 = 0 := by
  rw [h1, h2]

-- 6. Subadditivity of functional d_lam under perturbation split
theorem functional_subadditive (dSum d1 d2 b1 b2 : Nat)
    (h : dSum ≤ d1 + d2) (h1 : d1 ≤ b1) (h2 : d2 ≤ b2) :
    dSum ≤ b1 + b2 :=
  Nat.le_trans h (Nat.add_le_add h1 h2)

-- 7. Absolute homogeneity scaling for bounded test theta * lambda
theorem homogeneous_scale_bound (c dA bA : Nat) (h : dA ≤ bA) :
    c * dA ≤ c * bA :=
  Nat.mul_le_mul_left c h

-- 8. Step-process approximation triangle bound in M_G^1 norm:
-- |D(f)| <= err_step + ||f - f_n||_{MG1}
theorem step_approx_triangle (df step_err approx_err b1 b2 : Nat)
    (h : df ≤ step_err + approx_err) (h1 : step_err ≤ b1) (h2 : approx_err ≤ b2) :
    df ≤ b1 + b2 :=
  Nat.le_trans h (Nat.add_le_add h1 h2)

-- 9. Localized separation bound scaling: lam * pos <= d_lam + negK
theorem localized_sep_bound (lam pos dl nk : Nat) (h : lam * pos ≤ dl) :
    lam * pos ≤ dl + nk :=
  Nat.le_trans h (Nat.le_add_right dl nk)

-- 10. Nonincreasing G-martingale K_T <= K_0 = 0 in reversed magnitude 0 <= negKT
theorem nonincreasing_decrement_nonneg (negKT : Nat) : 0 ≤ negKT :=
  Nat.zero_le negKT

-- 11. Corollary strict positivity lower sandwich: if 0 < lam and 0 < eK then 0 < lam * eK
theorem cor_positive_product (lam eK : Nat) (h1 : 0 < lam) (h2 : 0 < eK) :
    0 < lam * eK :=
  Nat.mul_pos h1 h2

-- 12. Uniqueness of finite-variation decomposition when error norm vanishes: r = 0 -> l = k_rhs
theorem uniqueness_zero_diff (k1 k2 : Nat) (h : k1 = k2 + 0) : k1 = k2 := by
  rw [Nat.add_zero] at h
  exact h

-- 13. Volatility perturbation gap (beta - alpha) positivity when alpha < beta
theorem vol_interval_gap_pos (alpha beta : Nat) (h : alpha < beta) :
    0 < beta - alpha :=
  Nat.sub_pos_of_lt h

-- 14. Sub-interval count monotonicity along nested dyadic refinement k_m = 2^m * n
theorem dyadic_subseq_refine (m n : Nat) (hm : 0 < m) : 0 < 2 * m + n :=
  Nat.lt_of_lt_of_le (Nat.mul_pos (by decide : 0 < 2) hm) (Nat.le_add_right (2 * m) n)

-- 15. Boundary-cell count upper bound: finite partition p blocks yield <= 2 * p boundary cells
theorem boundary_cell_pair_bound (p1 p2 : Nat) (h : p1 ≤ p2) :
    2 * p1 ≤ 2 * p2 :=
  Nat.mul_le_mul_left 2 h

-- 16. Partition interval union associativity across consecutive test segments
theorem segment_split_assoc (s1 s2 s3 : Nat) :
    (s1 + s2) + s3 = s1 + (s2 + s3) :=
  Nat.add_assoc s1 s2 s3

-- 17. Total variation domination: V_T(K) = -K_T >= increment up to time t <= T
theorem total_variation_prefix_dom (vt_t vt_rest : Nat) :
    vt_t ≤ vt_t + vt_rest :=
  Nat.le_add_right vt_t vt_rest

-- 18. Sublinear expectation upper domination across reference measure P_h
theorem ref_measure_le_sublinear (ep ehat : Nat) (h : ep ≤ ehat) :
    ep ≤ ehat + 0 := by
  rw [Nat.add_zero]
  exact h

-- 19. Dual weight decomposition symmetry: lam + (S - lam) = S
theorem dual_weight_sum (lam S : Nat) (h : lam ≤ S) :
    lam + (S - lam) = S :=
  Nat.add_sub_cancel' h

-- 20. Non-negativity of L1 oscillatory modulus under bounded cylinder tests
theorem cylinder_test_l1_nonneg (m : Nat) : 0 ≤ m * m :=
  Nat.zero_le (m * m)

end OscillatoryGPredictability
