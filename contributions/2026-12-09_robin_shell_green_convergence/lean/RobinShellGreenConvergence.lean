namespace RobinShellGreenConvergence

def contractionNum (r1 r0 r2 : Int) : Int := max (r1 * r2) (r0 * r0)
def contractionDen (r0 r2 : Int) : Int := r0 * r2
def robinSlack (r1 r0 r2 : Int) : Int := contractionDen r0 r2 - contractionNum r1 r0 r2
def robinInnerOp (du alpha1 u : Int) : Int := -du + alpha1 * u
def robinOuterOp (du alpha2 u : Int) : Int := du + alpha2 * u
def geometricOptDefect (r1 r0 r2 : Int) : Int := (r1 * r2 - r0 * r0) * (r1 * r2 - r0 * r0)

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

theorem thm01_contraction_strictly_lt_one (r1 r0 r2 : Int) (hr1 : r1 < r0) (hr0p : 0 < r0) (hr2 : r0 < r2) :
    contractionNum r1 r0 r2 < contractionDen r0 r2 := by
  dsimp [contractionNum, contractionDen]
  have hr2p := Int.lt_trans hr0p hr2
  have hleft : r1 * r2 < r0 * r2 := Int.mul_lt_mul_of_pos_right hr1 hr2p
  have hright : r0 * r0 < r0 * r2 := Int.mul_lt_mul_of_pos_left hr2 hr0p
  cases Int.le_total (r1 * r2) (r0 * r0) with
  | inl h => rw [Int.max_eq_right h]; exact hright
  | inr h => rw [Int.max_eq_left h]; exact hleft

theorem thm02_robin_slack_pos (r1 r0 r2 : Int) (hr1 : r1 < r0) (hr0p : 0 < r0) (hr2 : r0 < r2) :
    0 < robinSlack r1 r0 r2 := by
  dsimp [robinSlack]
  exact Int.sub_pos.mpr (thm01_contraction_strictly_lt_one r1 r0 r2 hr1 hr0p hr2)

theorem thm03_contraction_den_pos (r0 r2 : Int) (hr0 : 0 < r0) (hr2 : 0 < r2) :
    0 < contractionDen r0 r2 := Int.mul_pos hr0 hr2

theorem thm04_geometric_mean_equal_ratios (r1 r0 r2 : Int) (h : r0 * r0 = r1 * r2) :
    contractionNum r1 r0 r2 = r1 * r2 := by
  dsimp [contractionNum]
  rw [h, Int.max_self]

theorem thm05_geometric_defect_nonneg (r1 r0 r2 : Int) :
    0 ≤ geometricOptDefect r1 r0 r2 := sq_nonneg (r1 * r2 - r0 * r0)

theorem thm06_geometric_defect_zero_at_mean (r1 r0 r2 : Int) (h : r0 * r0 = r1 * r2) :
    geometricOptDefect r1 r0 r2 = 0 := by
  dsimp [geometricOptDefect]
  rw [h, Int.sub_self, Int.mul_zero]

theorem thm07_contraction_lower_bound_sq (r1 r0 r2 : Int) :
    r0 * r0 ≤ contractionNum r1 r0 r2 := by
  dsimp [contractionNum]
  exact Int.le_max_right (r1 * r2) (r0 * r0)

theorem thm08_contraction_lower_bound_r1r2 (r1 r0 r2 : Int) :
    r1 * r2 ≤ contractionNum r1 r0 r2 := by
  dsimp [contractionNum]
  exact Int.le_max_left (r1 * r2) (r0 * r0)

theorem thm09_robin_const_sum (alpha1 alpha2 u : Int) :
    robinInnerOp 0 alpha1 u + robinOuterOp 0 alpha2 u = (alpha1 + alpha2) * u := by
  dsimp [robinInnerOp, robinOuterOp]
  rw [Int.zero_add, Int.zero_add, ← Int.add_mul]

theorem thm10_robin_neumann_opposite_flux (du u : Int) :
    robinInnerOp du 0 u + robinOuterOp du 0 u = 0 := by
  dsimp [robinInnerOp, robinOuterOp]
  rw [Int.zero_mul, Int.add_zero, Int.add_zero, Int.add_left_neg]

theorem thm11_robin_dirichlet_pos (alpha1 alpha2 u : Int) (ha1 : 0 ≤ alpha1) (ha2 : 0 ≤ alpha2) (hu : 0 ≤ u) :
    0 ≤ (alpha1 + alpha2) * u :=
  Int.mul_nonneg (Int.add_nonneg ha1 ha2) hu

theorem thm12_contraction_monotone_in_r1 (r1a r1b r0 r2 : Int) (hr2 : 0 ≤ r2) (h : r1a ≤ r1b) :
    contractionNum r1a r0 r2 ≤ contractionNum r1b r0 r2 := by
  dsimp [contractionNum]
  have hm := Int.mul_le_mul_of_nonneg_right h hr2
  cases Int.le_total (r1a * r2) (r0 * r0) with
  | inl h0 => rw [Int.max_eq_right h0]; exact Int.le_max_right (r1b * r2) (r0 * r0)
  | inr h0 => rw [Int.max_eq_left h0]; exact Int.le_trans hm (Int.le_max_left (r1b * r2) (r0 * r0))

theorem thm13_contraction_scale_quad (k _r1 r0 r2 : Int) :
    (k * r0) * (k * r2) = (k * k) * contractionDen r0 r2 := by
  dsimp [contractionDen]
  rw [Int.mul_assoc k r0 (k * r2), ← Int.mul_assoc r0 k r2, Int.mul_comm r0 k,
      Int.mul_assoc k r0 r2, ← Int.mul_assoc k k (r0 * r2)]

theorem thm14_contraction_unit_annulus_slack : robinSlack 1 2 4 = 4 := by decide

theorem thm15_robin_inner_antitone_flux (du1 du2 alpha1 u : Int) (hd : du1 ≤ du2) :
    robinInnerOp du2 alpha1 u ≤ robinInnerOp du1 alpha1 u := by
  dsimp [robinInnerOp]
  exact Int.add_le_add_right (Int.neg_le_neg hd) (alpha1 * u)

theorem thm16_robin_outer_monotone_flux (du1 du2 alpha2 u : Int) (hd : du1 ≤ du2) :
    robinOuterOp du1 alpha2 u ≤ robinOuterOp du2 alpha2 u := by
  dsimp [robinOuterOp]
  exact Int.add_le_add_right hd (alpha2 * u)

theorem thm17_shell_3d_deg_weight_pos (n : Int) (hn : 0 ≤ n) :
    0 < 2 * n + 1 := by
  have hm := Int.mul_nonneg (by decide : (0 : Int) ≤ 2) hn
  have ha := Int.add_lt_add_right (by decide : (0 : Int) < 1) (2 * n)
  rw [Int.zero_add, Int.add_comm 1 (2 * n)] at ha
  have ha2 := Int.add_le_add_right hm 1
  rw [Int.zero_add] at ha2
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ha2

theorem thm18_series_telescope_n1 (q : Int) : (1 - q) * q = q - q * q :=
  Int.sub_mul 1 q q |>.trans (by rw [Int.one_mul])

theorem thm19_series_telescope_general (q sN : Int) :
    (1 - q) * sN = sN - q * sN := by
  rw [Int.sub_mul, Int.one_mul]

theorem thm20_contraction_r0_eq_r1_boundary (r1 r2 : Int) :
    contractionNum r1 r1 r2 = r1 * r2 ∨ contractionNum r1 r1 r2 = r1 * r1 := by
  dsimp [contractionNum]
  cases Int.le_total (r1 * r2) (r1 * r1) with
  | inl hm => exact Or.inr (Int.max_eq_right hm)
  | inr hm => exact Or.inl (Int.max_eq_left hm)

end RobinShellGreenConvergence
