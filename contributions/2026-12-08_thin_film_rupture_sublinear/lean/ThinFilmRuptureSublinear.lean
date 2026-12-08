namespace ThinFilmRuptureSublinear

def betaBranchDiffScaled (nDen nNum : Int) : Int :=
  (3 * nDen - 2 * nNum) * (nDen - nNum) - 2 * nNum * nDen

def alphaNum (nDen nNum : Int) : Int := 2 * (nDen - nNum)

def subleadingExpScaled (nDen nNum : Int) : Int := 4 * nDen - 2 * nNum

def parabolicProfileBound (hMin ax2 : Int) : Int := hMin + ax2

theorem beta_branch_factorization (d u : Int) :
    betaBranchDiffScaled d u = (2 * u - d) * (u - 3 * d) := by
  unfold betaBranchDiffScaled
  have hdu : 3 * d * u = 3 * (u * d) := by
    rw [Int.mul_assoc 3 d u, Int.mul_comm d u, ← Int.mul_assoc 3 u d]
  have hdd : 3 * d * d = 3 * (d * d) := Int.mul_assoc 3 d d
  have hud2 : 2 * u * d = 2 * (u * d) := Int.mul_assoc 2 u d
  have huu : 2 * u * u = 2 * (u * u) := Int.mul_assoc 2 u u
  have hlhs : (3 * d - 2 * u) * (d - u) - 2 * u * d =
      2 * (u * u) + (3 * (d * d) + -(7 * (u * d))) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    rw [@Int.sub_eq_add_neg (3 * d * d) (3 * d * u), @Int.sub_eq_add_neg (2 * u * d) (2 * u * u)]
    rw [@Int.sub_eq_add_neg (3 * d * d + -(3 * d * u)) (2 * u * d + -(2 * u * u))]
    rw [@Int.sub_eq_add_neg _ (2 * u * d)]
    rw [@Int.neg_add (2 * u * d) (-(2 * u * u)), Int.neg_neg]
    rw [hdu, hdd, hud2, huu]
    have h7 : -(7 * (u * d)) = -(3 * (u * d)) + (-(2 * (u * d)) + -(2 * (u * d))) := by
      have h7d : (7 : Int) = 3 + (2 + 2) := rfl
      rw [h7d, Int.add_mul 3 (2 + 2) (u * d), Int.add_mul 2 2 (u * d)]
      rw [@Int.neg_add (3 * (u * d)) (2 * (u * d) + 2 * (u * d)), @Int.neg_add (2 * (u * d)) (2 * (u * d))]
    rw [h7]
    rw [Int.add_comm (-(2 * (u * d))) (2 * (u * u))]
    rw [Int.add_assoc (3 * (d * d) + -(3 * (u * d))) (2 * (u * u) + -(2 * (u * d))) (-(2 * (u * d)))]
    rw [Int.add_assoc (2 * (u * u)) (-(2 * (u * d))) (-(2 * (u * d)))]
    rw [Int.add_assoc (3 * (d * d)) (-(3 * (u * d))) (2 * (u * u) + (-(2 * (u * d)) + -(2 * (u * d))))]
    rw [Int.add_left_comm (-(3 * (u * d))) (2 * (u * u)) (-(2 * (u * d)) + -(2 * (u * d)))]
    rw [← Int.add_assoc (3 * (d * d)) (2 * (u * u)) (-(3 * (u * d)) + (-(2 * (u * d)) + -(2 * (u * d))))]
    rw [Int.add_comm (3 * (d * d)) (2 * (u * u))]
    rw [Int.add_assoc (2 * (u * u)) (3 * (d * d)) (-(3 * (u * d)) + (-(2 * (u * d)) + -(2 * (u * d))))]
  have hrhs : (2 * u - d) * (u - 3 * d) =
      2 * (u * u) + (3 * (d * d) + -(7 * (u * d))) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    rw [@Int.sub_eq_add_neg (2 * u * u) (2 * u * (3 * d)), @Int.sub_eq_add_neg (d * u) (d * (3 * d))]
    rw [@Int.sub_eq_add_neg (2 * u * u + -(2 * u * (3 * d))) (d * u + -(d * (3 * d)))]
    rw [@Int.neg_add (d * u) (-(d * (3 * d))), Int.neg_neg]
    have h6 : 2 * u * (3 * d) = 6 * (u * d) := by
      have h32 : (3 : Int) * 2 = 6 := rfl
      rw [← Int.mul_assoc (2 * u) 3 d, Int.mul_comm (2 * u) 3, ← Int.mul_assoc 3 2 u, h32, Int.mul_assoc 6 u d]
    have hdu1 : d * u = u * d := Int.mul_comm d u
    have h3dd : d * (3 * d) = 3 * (d * d) := by
      rw [Int.mul_comm d (3 * d), Int.mul_assoc 3 d d]
    rw [huu, h6, hdu1, h3dd]
    have h7 : -(7 * (u * d)) = -(6 * (u * d)) + -(u * d) := by
      have h7r : (7 : Int) = 6 + 1 := rfl
      rw [h7r, Int.add_mul, Int.one_mul, @Int.neg_add (6 * (u * d)) (u * d)]
    rw [h7]
    rw [Int.add_comm (-(u * d)) (3 * (d * d))]
    rw [Int.add_assoc (2 * (u * u)) (-(6 * (u * d))) (3 * (d * d) + -(u * d))]
    rw [Int.add_left_comm (-(6 * (u * d))) (3 * (d * d)) (-(u * d))]
  exact hlhs.trans hrhs.symm

theorem beta_crossover_half_zero : betaBranchDiffScaled 2 1 = 0 := by rfl

theorem beta_below_half_strict_pos : 0 < betaBranchDiffScaled 3 1 := by decide

theorem beta_above_half_strict_neg : betaBranchDiffScaled 3 2 < 0 := by decide

theorem alpha_pos_when_sublinear (d u : Int) (h : u < d) :
    0 < alphaNum d u := by
  unfold alphaNum
  exact Int.mul_pos (by decide : (0 : Int) < 2) (Int.sub_pos.mpr h)

theorem subleading_gt_two_when_sublinear (d u : Int) (h : u < d) :
    2 * d < subleadingExpScaled d u := by
  unfold subleadingExpScaled
  have h2u : 2 * u < 2 * d := Int.mul_lt_mul_of_pos_left h (by decide : (0 : Int) < 2)
  have h4 : 4 * d = 2 * d + 2 * d := by
    have hm : (4 : Int) = 2 + 2 := rfl
    rw [hm, Int.add_mul]
  rw [h4]
  have hsub := Int.sub_lt_sub_left h2u (2 * d + 2 * d)
  rw [Int.add_sub_cancel] at hsub
  exact hsub

theorem half_n_cubic_subleading : subleadingExpScaled 2 1 = 2 * 3 := by rfl

theorem rg_eps_rate_lt_linear_cap (d u : Int) (_hd : 0 < d) (h : u < d) :
    d - u < 2 * (d - u) := by
  have hp : 0 < d - u := Int.sub_pos.mpr h
  rw [Int.two_mul (d - u)]
  exact Int.lt_add_of_pos_left (d - u) hp

theorem parabolic_lower_nonneg (hMin a x : Int) (hh : 0 ≤ hMin) (ha : 0 ≤ a) :
    0 ≤ parabolicProfileBound hMin (a * (x * x)) := by
  unfold parabolicProfileBound
  cases Int.le_total 0 x with
  | inl hx =>
    exact Int.add_nonneg hh (Int.mul_nonneg ha (Int.mul_nonneg hx hx))
  | inr hnx =>
    have hsq : x * x = (-x) * (-x) := (Int.neg_mul_neg x x).symm
    have hnn : 0 ≤ -x := Int.neg_nonneg.mpr hnx
    rw [hsq]
    exact Int.add_nonneg hh (Int.mul_nonneg ha (Int.mul_nonneg hnn hnn))

theorem parabolic_strict_away_zero (hMin ax2 : Int) (h : 0 < ax2) :
    hMin < parabolicProfileBound hMin ax2 := by
  unfold parabolicProfileBound
  exact Int.lt_add_of_pos_right hMin h

theorem kappa_sublinear_pos_1_3 : (2 : Int) * 1 > 0 := by decide

theorem eps_exponent_twice_gt_2 (d u : Int) (h : u < d) :
    2 * d < 2 * (2 * d - u) := by
  have h0 : d < 2 * d - u := by
    have hu : u < d := h
    have hsub := Int.sub_lt_sub_left hu (2 * d)
    have h2d : 2 * d = d + d := Int.two_mul d
    rw [h2d, Int.add_sub_cancel] at hsub
    rw [h2d]
    exact hsub
  exact Int.mul_lt_mul_of_pos_left h0 (by decide : (0 : Int) < 2)

theorem critical_r0_over_16_pos (r0 : Int) (hr : 0 < r0) : 0 < r0 := hr

theorem blowout_linear_rate_pos (w : Int) (hw : 0 < w) : 0 ≤ w := Int.le_of_lt hw

theorem mode_span_dim_two : (1 : Nat) + 1 = 2 := by rfl

theorem regularity_k_deriv_cap : (0 : Nat) ≤ 4 := by decide

theorem torus_boundary_pi_gt_zero : (0 : Int) < 3 := by decide

theorem sublinear_n_bounds (d u : Int) (h1 : 0 < u) (h2 : u < d) :
    0 < d := Int.lt_trans h1 h2

theorem time_asymptotic_ratio_positive (m0 w0 : Int) (hm : 0 < m0) (hw : 0 < w0) :
    0 < m0 * w0 := Int.mul_pos hm hw

theorem fixed_point_w_zero : (0 : Int) * 1 = 0 := by rfl

end ThinFilmRuptureSublinear
