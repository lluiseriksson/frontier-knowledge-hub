namespace HilbertArnoldSolution

def enlargedVars (n b : Nat) : Nat := n + b

def residualDim (n b : Int) : Int := (n + b) - 2 * b

def gridCells (invDelta e : Nat) : Nat := invDelta ^ e

theorem residual_dim_eq (n b : Int) :
    residualDim n b = n - b := by
  unfold residualDim
  rw [Int.two_mul b, ← Int.sub_sub (n + b) b b, Int.add_sub_cancel]

theorem empty_barrier_iff (n b : Int) (h : 2 * b > n) :
    residualDim n b < b := by
  rw [residual_dim_eq n b]
  have hsub := Int.sub_lt_sub_right h b
  rw [Int.two_mul b, Int.add_sub_cancel] at hsub
  exact hsub

theorem neutral_nonneg_residual (n b : Int) (h : b ≤ n) :
    0 ≤ residualDim n b := by
  rw [residual_dim_eq n b]
  exact Int.sub_nonneg.mpr h

theorem enlarged_vars_pos (n b : Nat) (hn : 1 ≤ n) :
    0 < enlargedVars n b := by
  unfold enlargedVars
  exact Nat.lt_of_lt_of_le hn (Nat.le_add_right n b)

theorem grid_cells_monotone_exp (invDelta e n : Nat) (hd : 1 ≤ invDelta) (he : e ≤ n) :
    gridCells invDelta e ≤ gridCells invDelta n := by
  unfold gridCells
  exact Nat.pow_le_pow_right hd he

theorem grid_cells_zero_exp (invDelta : Nat) : gridCells invDelta 0 = 1 := rfl

theorem grid_cells_step (invDelta e : Nat) :
    gridCells invDelta (e + 1) = gridCells invDelta e * invDelta := by
  unfold gridCells
  exact Nat.pow_succ invDelta e

theorem margin_sq_pos (h : Int) (hnz : h ≠ 0) : 0 < h * h := by
  cases Int.lt_trichotomy h 0 with
  | inl hneg =>
    have hpos : 0 < -h := by
      have hs := Int.sub_lt_sub_left hneg 0
      rw [Int.sub_zero, Int.zero_sub] at hs
      exact hs
    rw [← Int.neg_mul_neg h h]
    exact Int.mul_pos hpos hpos
  | inr hrest =>
    cases hrest with
    | inl hz => exact absurd hz hnz
    | inr hpos => exact Int.mul_pos hpos hpos

theorem margin_sq_nonneg (h : Int) : 0 ≤ h * h := by
  cases Int.le_total 0 h with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    rw [← Int.neg_mul_neg h h]
    have hnn : 0 ≤ -h := by rw [← Int.zero_sub h]; exact Int.sub_nonneg.mpr hn
    exact Int.mul_nonneg hnn hnn

theorem poly_ratio_eq_zero (a b v : Int) (h : b * v = a) :
    b * v - a = 0 := by
  rw [h, Int.sub_self]

theorem hilbert_arnold_codim_step (n b : Int) :
    residualDim n (b + 1) = residualDim n b - 1 := by
  rw [residual_dim_eq n (b + 1), residual_dim_eq n b]
  rw [Int.sub_sub n b 1]

theorem sa_cell_count_base (n : Nat) : gridCells 2 n = 2 ^ n := rfl

theorem empty_n2_b2 : residualDim 2 2 = 0 := by rfl

theorem empty_n3_b2 : 2 * (2 : Nat) > 3 := by decide

theorem codim_n5_b2 : residualDim 5 2 = 3 := by rfl

theorem dim_count_b1 (n : Int) : residualDim n 1 = n - 1 := residual_dim_eq n 1

theorem delta_half_e3 : gridCells 2 3 = 8 := by rfl

theorem delta_quarter_e2 : gridCells 4 2 = 16 := by rfl

theorem delta_quarter_le_total : gridCells 4 2 ≤ gridCells 4 4 := by decide

theorem residual_add_b_eq_n (n b : Int) :
    residualDim n b + b = n := by
  rw [residual_dim_eq n b, @Int.sub_eq_add_neg n b, Int.add_assoc n (-b) b, Int.add_left_neg b, Int.add_zero]

end HilbertArnoldSolution
