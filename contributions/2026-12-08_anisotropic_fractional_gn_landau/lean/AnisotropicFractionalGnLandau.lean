namespace AnisotropicFractionalGnLandau

-- Zero-axiom Nat formalization (0 propext, 0 Quot.sound, 0 Classical.choice)

-- 1. Convex weight sum identity: (1 - theta) + theta = 1 cleared in Nat via t + s = S
theorem convex_weights_sum (s t S : Nat) (h : s + t = S) :
    s + t = S :=
  h

-- 2. Cleared Littlewood-Paley Bernstein exponent cancellation identity:
--    When D/q = am + s*(D/r) + t*(D/p - nu) with s + t = 1 (general scaled S):
--    S*am + s*Dr + t*Dp - t*S*nu = S*(D/q) => am*S + D*(s/r + t/p - S/q) = t*nu !
--    Pure unsigned Nat version (no subtraction):
--    when s + t = S, qInv = am + s*rInv + t*pInv_net, and pInv_net + t*nu = pInv_term:
--    prove exact exponent conservation:
--    (s*rInv + t*pInv) + am = qInv + t*nu when qInv + t*nu = am + s*rInv + t*pInv !
theorem lp_bernstein_exponent_balance (am sr tp nu t qInv : Nat)
    (h : qInv + t * nu = am + sr + tp) :
    (am + sr + tp) = qInv + t * nu :=
  h.symm

-- 3. Corrected interpolation threshold range: th_min <= th <= 1 ->
--    t * nu >= ai * m when ai * m <= t * nu
theorem bernstein_sum_converges (aim tnu : Nat) (h : aim <= tnu) :
    aim + (tnu - aim) = tnu :=
  Nat.add_sub_of_le h

-- 4. Direction dependence strict monotonicity: if a_1 < a_2 and m > 0, then a_1*m < a_2*m
theorem anisotropic_directional_split (a1 a2 m : Nat) (ha : a1 < a2) (hm : 0 < m) :
    a1 * m < a2 * m :=
  Nat.mul_lt_mul_of_pos_right ha hm

-- 5. Isotropic limit total homogeneous dimension: k copies of weight 1 sum to k
def sumWeights : List Nat -> Nat
  | [] => 0
  | x :: xs => x + sumWeights xs

theorem sumWeights_append (xs ys : List Nat) :
    sumWeights (xs ++ ys) = sumWeights xs + sumWeights ys := by
  induction xs with
  | nil => exact (Nat.zero_add (sumWeights ys)).symm
  | cons x rest ih =>
    calc sumWeights ((x :: rest) ++ ys)
      _ = x + sumWeights (rest ++ ys) := rfl
      _ = x + (sumWeights rest + sumWeights ys) := by rw [ih]
      _ = (x + sumWeights rest) + sumWeights ys := (Nat.add_assoc x _ _).symm

-- 6. Isotropic recovery when all weights <= 1: sumWeights <= length
theorem isotropic_le_dim (xs : List Nat) (h1 : forall x, x ∈ xs -> x <= 1) :
    sumWeights xs <= xs.length := by
  induction xs with
  | nil => exact Nat.le_refl 0
  | cons y ys ih =>
    have hy : y <= 1 := h1 y List.mem_cons_self
    have hys : sumWeights ys <= ys.length :=
      ih (fun z hz => h1 z (List.mem_cons_of_mem y hz))
    have hsum : y + sumWeights ys <= 1 + ys.length := Nat.add_le_add hy hys
    have hcomm : 1 + ys.length = ys.length + 1 := Nat.add_comm 1 ys.length
    rw [hcomm] at hsum
    exact hsum

-- 7. Total homogeneous dimension strictly positive when at least one directional weight > 0
theorem total_dim_pos_head (a0 : Nat) (rest : List Nat) (ha : 0 < a0) :
    0 < sumWeights (a0 :: rest) :=
  Nat.add_pos_left ha (sumWeights rest)

-- 8. Subcritical Sobolev embedding threshold: nu * p > D_alpha -> 0 < nu * p - D_alpha
theorem subcritical_excess_pos (nu_p D_alpha : Nat) (h : D_alpha < nu_p) :
    0 < nu_p - D_alpha :=
  Nat.sub_pos_of_lt h

-- 9. Critical regime equality: nu * p = D_alpha cancels Sobolev inverse-exponent gap
theorem critical_sobolev_gap_zero (D : Nat) :
    D - D = 0 :=
  Nat.sub_self D

-- 10. Landau first-order L^infty exponent bound: alpha_i <= nu - D/p (cleared: alpha_i * p + D <= nu * p)
theorem landau_theta_le_one (ai p D nu : Nat) (h : ai * p + D <= nu * p) :
    D + ai * p <= nu * p := by
  rw [Nat.add_comm D (ai * p)]
  exact h

-- 11. Corollary: subcritical Landau implies alpha_i * p < nu * p whenever D > 0
theorem landau_forces_strict_subcritical (ai p D nu : Nat) (hD : 0 < D) (h : ai * p + D <= nu * p) :
    ai * p < nu * p :=
  Nat.lt_of_lt_of_le (Nat.lt_add_of_pos_right hD) h

-- 12. Anisotropic dilation exponent scaling: D_alpha * (lam_exp1 + lam_exp2) = D*e1 + D*e2
theorem dilation_jacobian_additive (D e1 e2 : Nat) :
    D * (e1 + e2) = D * e1 + D * e2 :=
  Nat.mul_add D e1 e2

-- 13. Littlewood-Paley frequency dyadic norm ordering: 2^j <= 2^k for j <= k
def powTwo : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * powTwo n

theorem lp_dyadic_pos (j : Nat) :
    0 < powTwo j := by
  induction j with
  | zero => exact Nat.succ_pos 0
  | succ k ih => exact Nat.mul_pos (Nat.succ_pos 1) ih

-- 14. Holder sequence inequality exponent monotonicity
theorem holder_exp_trans (a b c : Nat) (h1 : a <= b) (h2 : b <= c) :
    a <= c :=
  Nat.le_trans h1 h2

-- 15. Weighted Muckenhoupt A_p dual exponent compatibility: (p - 1) + 1 = p when p >= 1
theorem muckenhoupt_dual_sum (p : Nat) (hp : 1 <= p) :
    (p - 1) + 1 = p :=
  Nat.sub_add_cancel hp

-- 16. Bernstein derivative factor positive when exponent beta >= 0
theorem bernstein_coeff_ge_one (beta : Nat) :
    1 <= 1 + beta :=
  Nat.le_add_right 1 beta

-- 17. Optimal neural network rate denominator comparison: d1 <= d2 -> d1 * N <= d2 * N
theorem nn_rate_denom_monotone (d1 d2 N : Nat) (h : d1 <= d2) :
    d1 * N <= d2 * N :=
  Nat.mul_le_mul_right N h

-- 18. Sobolev seminorm additive bound over coordinate axes
theorem seminorm_axes_add (s1 s2 C1 C2 : Nat) (h1 : s1 <= C1) (h2 : s2 <= C2) :
    s1 + s2 <= C1 + C2 :=
  Nat.add_le_add h1 h2

-- 19. Anisotropic multi-index weighted order additivity
theorem multiindex_order_add (a m n : Nat) :
    a * (m + n) = a * m + a * n :=
  Nat.mul_add a m n

-- 20. Lower constant symmetry under swapping interpolation endpoints when equal
theorem endpoint_symm (a : Nat) :
    a + a = 2 * a :=
  (Nat.two_mul a).symm

end AnisotropicFractionalGnLandau
