namespace BilevelConstrainedHypergradient

/-- Strongly-semismooth gradient descent step margin `1 - 4 * mf * eta`. -/
def gdStepMargin (mf eta : Int) : Int := 1 - 4 * mf * eta

/-- Generalized hypergradient linear combination `dfx - ax * v`. -/
def hypergrad1D (dfx ax v : Int) : Int := dfx - ax * v

/-- Dempe-Dutta exact piecewise objective slope `4 * x - 2`. -/
def dempeDuttaGrad (x : Int) : Int := 4 * x - 2

theorem gdStepMargin_pos {mf eta bound : Int} (h : 4 * mf * eta < bound) :
    0 < bound - 4 * mf * eta := Int.sub_pos.mpr h

theorem gdStepMargin_zero_step (mf : Int) : gdStepMargin mf 0 = 1 := by
  dsimp [gdStepMargin]
  rw [Int.mul_zero, Int.sub_zero]

theorem hypergrad1D_zero_coupling (dfx v : Int) : hypergrad1D dfx 0 v = dfx := by
  dsimp [hypergrad1D]
  rw [Int.zero_mul, Int.sub_zero]

theorem hypergrad1D_linear_shift (dfx1 dfx2 ax v : Int) :
    hypergrad1D (dfx1 + dfx2) ax v = hypergrad1D dfx1 ax v + dfx2 := by
  dsimp [hypergrad1D]
  rw [Int.sub_eq_add_neg (a := dfx1 + dfx2) (b := ax * v)]
  rw [Int.add_assoc dfx1 dfx2 (-(ax * v)), Int.add_comm dfx2 (-(ax * v))]
  rw [← Int.add_assoc dfx1 (-(ax * v)) dfx2, ← Int.sub_eq_add_neg (a := dfx1) (b := ax * v)]

theorem hypergrad1D_neg_ax (dfx ax v : Int) :
    hypergrad1D dfx (-ax) v = dfx + ax * v := by
  dsimp [hypergrad1D]
  rw [Int.neg_mul ax v, Int.sub_eq_add_neg (a := dfx) (b := -(ax * v)), Int.neg_neg]

theorem dempeDuttaGrad_pos_above_one {x : Int} (h : 1 <= x) :
    0 < dempeDuttaGrad x := by
  dsimp [dempeDuttaGrad]
  have hx4 : 4 <= 4 * x := by
    have hm := Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) <= 4)
    rw [Int.mul_one] at hm
    exact hm
  have h24 : (2 : Int) < 4 := by decide
  exact Int.sub_pos.mpr (Int.lt_of_lt_of_le h24 hx4)

theorem ncp_min_eq_zero_left {b : Int} (hb : 0 <= b) : Nat.min 0 (Int.toNat b) = 0 := by
  have _ := hb
  exact Nat.min_eq_left (Nat.zero_le (Int.toNat b))

theorem ncp_complement_prod_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b := Int.mul_nonneg ha hb

theorem ncp_complement_swap (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem semismooth_err_sq_nonneg (err : Int) : 0 <= err * err := by
  cases Int.le_total 0 err with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -err := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem semismooth_monotone_bound {e1 e2 mf : Int} (hm : 0 <= mf) (he : e1 <= e2) :
    mf * e1 <= mf * e2 := Int.mul_le_mul_of_nonneg_left he hm

theorem inv_perturbation_prod_nonneg {nA nAB nB : Int}
    (ha : 0 <= nA) (hab : 0 <= nAB) (hb : 0 <= nB) :
    0 <= nA * nAB * nB := Int.mul_nonneg (Int.mul_nonneg ha hab) hb

theorem global_lipschitz_ratio_symm (mu cpx : Int) : mu * cpx = cpx * mu :=
  Int.mul_comm mu cpx

theorem elastic_nugget_diag_pos {x rho : Int} (hx : 0 <= x) (hr : 0 < rho) :
    0 < x + rho := by
  have h1 := Int.add_lt_add_of_le_of_lt hx hr
  rw [Int.zero_add] at h1
  exact h1

theorem lower_level_gap_nonneg {gOpt gFeas : Int} (h : gOpt <= gFeas) :
    0 <= gFeas - gOpt := Int.sub_nonneg.mpr h

theorem outer_dim_pos {nx ny : Nat} (hx : 1 <= nx) (hy : 1 <= ny) :
    1 <= nx * ny := Nat.mul_le_mul hx hy

theorem iteration_horizon_pos {tMax : Nat} (h : 1 <= tMax) : 0 < tMax := h

theorem active_set_count_le (a total : Nat) (h : a <= total) : a <= total + 1 :=
  Nat.le_trans h (Nat.le_succ total)

theorem clarke_conv_pair_sum (w1 w2 : Int) : w1 + w2 = w2 + w1 := Int.add_comm w1 w2

theorem implicit_jacobian_trace_zero (t : Int) : t - t = 0 := Int.sub_self t

end BilevelConstrainedHypergradient
