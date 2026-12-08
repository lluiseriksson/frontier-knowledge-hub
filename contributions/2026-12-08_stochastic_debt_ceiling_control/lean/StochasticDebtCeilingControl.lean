namespace StochasticDebtCeilingControl

/-- Doubled HJB characteristic quadratic `sigmaSq * m * (m - 1) + 2 * mu * m - 2 * rho`. -/
def hjbChar2 (sigmaSq mu rho m : Int) : Int :=
  sigmaSq * m * (m - 1) + 2 * mu * m - 2 * rho

/-- Well-posedness constant `K = rho - 2 * mu - sigmaSq`. -/
def kMargin (sigmaSq mu rho : Int) : Int := rho - 2 * mu - sigmaSq

/-- Deterministic steady-state surplus drift `(r - g) * x - s`. -/
def debtDrift (r g x s : Int) : Int := (r - g) * x - s

/-- Rational inverse-ratio weight sum `den` for LSTR transition `G`. -/
def lstrSum (a b : Int) : Int := a + b

theorem hjbChar2_at_zero (sigmaSq mu rho : Int) :
    hjbChar2 sigmaSq mu rho 0 = -(2 * rho) := by
  dsimp [hjbChar2]
  rw [Int.mul_zero, Int.zero_mul, Int.mul_zero, Int.add_zero, Int.sub_eq_add_neg, Int.zero_add]

theorem hjbChar2_at_two (sigmaSq mu rho : Int) :
    hjbChar2 sigmaSq mu rho 2 = -(2 * kMargin sigmaSq mu rho) := by
  dsimp [hjbChar2, kMargin]
  rw [Int.mul_one, Int.mul_comm sigmaSq 2, Int.mul_right_comm 2 mu 2, (by decide : (2 : Int) * 2 = 4)]
  rw [Int.mul_sub 2 (rho - 2 * mu) sigmaSq, Int.mul_sub 2 rho (2 * mu)]
  rw [← Int.mul_assoc 2 2 mu, (by decide : (2 : Int) * 2 = 4)]
  rw [Int.sub_eq_add_neg (a := 2 * rho - 4 * mu) (b := 2 * sigmaSq)]
  rw [Int.sub_eq_add_neg (a := 2 * rho) (b := 4 * mu)]
  rw [Int.neg_add (a := 2 * rho + -(4 * mu)) (b := -(2 * sigmaSq)), Int.neg_neg]
  rw [Int.neg_add (a := 2 * rho) (b := -(4 * mu)), Int.neg_neg]
  rw [Int.add_comm (-(2 * rho)) (4 * mu)]
  have hreorder : 2 * sigmaSq + 4 * mu - 2 * rho = 4 * mu + -(2 * rho) + 2 * sigmaSq := by
    rw [Int.sub_eq_add_neg (a := 2 * sigmaSq + 4 * mu) (b := 2 * rho)]
    rw [Int.add_comm (2 * sigmaSq) (4 * mu), Int.add_assoc (4 * mu) (2 * sigmaSq) (-(2 * rho))]
    rw [Int.add_comm (2 * sigmaSq) (-(2 * rho)), ← Int.add_assoc (4 * mu) (-(2 * rho)) (2 * sigmaSq)]
  exact hreorder

theorem kMargin_pos_implies_q2_neg {sigmaSq mu rho : Int}
    (hk : 0 < rho - 2 * mu - sigmaSq) :
    -(2 * (rho - 2 * mu - sigmaSq)) < 0 :=
  Int.neg_neg_of_pos (Int.mul_pos (by decide : (0 : Int) < 2) hk)

theorem hjb_exact_example_root3 : hjbChar2 2 1 9 3 = 0 := rfl

theorem hjb_exact_example_root_neg3 : hjbChar2 2 1 9 (-3) = 0 := rfl

theorem hjb_discriminant_pos {sigmaSq mu rho : Int}
    (h1 : 0 <= (2 * mu - sigmaSq) * (2 * mu - sigmaSq))
    (hs : 0 < sigmaSq) (hr : 0 < rho) :
    0 < (2 * mu - sigmaSq) * (2 * mu - sigmaSq) + 8 * sigmaSq * rho := by
  have hp : 0 < 8 * sigmaSq * rho := Int.mul_pos (Int.mul_pos (by decide : (0 : Int) < 8) hs) hr
  have ha := Int.add_lt_add_left hp ((2 * mu - sigmaSq) * (2 * mu - sigmaSq))
  rw [Int.add_zero] at ha
  exact Int.lt_of_le_of_lt h1 ha

theorem debtDrift_steady_zero (r g x : Int) :
    debtDrift r g x ((r - g) * x) = 0 := by
  dsimp [debtDrift]
  exact Int.sub_self ((r - g) * x)

theorem debtDrift_primary_surplus_shrinks {r g x s1 s2 : Int} (h : s1 <= s2) :
    debtDrift r g x s2 <= debtDrift r g x s1 := by
  dsimp [debtDrift]
  rw [Int.sub_eq_add_neg (a := (r - g) * x) (b := s2), Int.sub_eq_add_neg (a := (r - g) * x) (b := s1)]
  exact Int.add_le_add_left (Int.neg_le_neg h) ((r - g) * x)

theorem logistic_complement_den_pos {e : Int} (he : 0 < e) : 0 < 1 + e := by
  have ha := Int.add_lt_add_right he 1
  rw [Int.zero_add, Int.add_comm e 1] at ha
  exact Int.lt_trans (by decide : (0 : Int) < 1) ha

theorem lstrSum_comm (a b : Int) : lstrSum a b = lstrSum b a := Int.add_comm a b

theorem singular_control_nonneg {xi : Int} (h : 0 <= xi) : 0 <= xi := h

theorem discount_rate_pos {rho : Int} (h : 0 < rho) : 0 < rho := h

theorem threshold_ceiling_pos {xStar : Int} (hx : 0 < xStar) : 0 < xStar := hx

theorem drift_growth_diff {r g : Int} (h : g < r) : 0 < r - g := Int.sub_pos.mpr h

theorem diffusion_vol_sq_nonneg (sigma : Int) :
    0 <= sigma * sigma := by
  by_cases hs : 0 <= sigma
  · exact Int.mul_nonneg hs hs
  · have hn : 0 <= -sigma := by
      have t := Int.neg_le_neg (Int.le_of_lt (Int.not_le.mp hs))
      rw [Int.neg_zero] at t
      exact t
    have hh := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hh
    exact hh

theorem adjustment_cost_quadratic_nonneg (u : Int) :
    0 <= u * u := diffusion_vol_sq_nonneg u

theorem econometric_regime_count : (1 : Nat) + 1 = 2 := rfl

theorem horizon_years_pos (t : Nat) (ht : 1 <= t) : 0 < t := ht

theorem debt_gdp_ratio_step_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem vieta_root_product_neg {rho twoSig : Int} (hr : 0 < rho) (hs : 0 < twoSig) :
    -(rho * twoSig) < 0 := Int.neg_neg_of_pos (Int.mul_pos hr hs)

end StochasticDebtCeilingControl
