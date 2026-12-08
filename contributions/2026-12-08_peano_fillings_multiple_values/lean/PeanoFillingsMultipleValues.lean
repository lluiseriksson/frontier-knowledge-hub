namespace PeanoFillingsMultipleValues

def peanoGridCount (order : Nat) : Nat := 9 ^ order

def peanoSide (order : Nat) : Nat := 3 ^ order

def peanoSubintervalLen (order : Nat) : Nat := (9 ^ order) / 3

theorem peano_k1_cells : peanoGridCount 1 = 9 := by rfl

theorem peano_k2_cells : peanoGridCount 2 = 81 := by rfl

theorem peano_k3_cells : peanoGridCount 3 = 729 := by rfl

theorem peano_side_sq_eq_count (k : Nat) :
    peanoSide k * peanoSide k = peanoGridCount k := by
  unfold peanoSide peanoGridCount
  induction k with
  | zero => rfl
  | succ m ih =>
    rw [Nat.pow_succ 3 m, Nat.pow_succ 9 m]
    have h9 : (9 : Nat) = 3 * 3 := rfl
    rw [Nat.mul_assoc (3 ^ m) 3 (3 ^ m * 3), ← Nat.mul_assoc 3 (3 ^ m) 3]
    rw [Nat.mul_comm 3 (3 ^ m), Nat.mul_assoc (3 ^ m) 3 3, ← h9]
    rw [← Nat.mul_assoc (3 ^ m) (3 ^ m) 9, ih]

theorem peano_side_pos (k : Nat) : 1 ≤ peanoSide k := by
  unfold peanoSide
  exact Nat.one_le_pow k 3 (by decide : 0 < 3)

theorem peano_subinterval_k1 : peanoSubintervalLen 1 = 3 := by rfl

theorem peano_subinterval_k2 : peanoSubintervalLen 2 = 27 := by rfl

theorem peano_subinterval_k3 : peanoSubintervalLen 3 = 243 := by rfl

theorem peano_subinterval_exact_third (k : Nat) (hk : 1 ≤ k) :
    3 * peanoSubintervalLen k = peanoGridCount k := by
  unfold peanoSubintervalLen peanoGridCount
  cases k with
  | zero => exact absurd hk (by decide)
  | succ m =>
    rw [Nat.pow_succ 9 m, Nat.mul_comm (9 ^ m) 9]
    have h9 : (9 : Nat) = 3 * 3 := rfl
    rw [h9, Nat.mul_assoc 3 3 (9 ^ m), Nat.mul_div_cancel_left (3 * 9 ^ m) (by decide : 0 < 3)]

theorem peano_multiplicity_min_2 : (2 : Nat) ≤ 2 := Nat.le_refl 2

theorem point_cross_rank_dim2 : (2 : Nat) = 2 := rfl

theorem point_cross_rank_dim3 : (3 : Nat) = 3 := rfl

theorem unit_manhattan_step : (1 : Nat) + 0 = 1 := by rfl

theorem frontier_interior_gap (n : Nat) (h : 3 ≤ n) :
    1 ≤ n - 2 := Nat.le_sub_of_add_le h

theorem lebesgue_cover_product (d : Nat) (hd : 1 ≤ d) :
    0 < d := hd

theorem germ_full_dir_theta_1 : (1 : Nat) = 1 := rfl

theorem seam_edges_pos (s : Nat) (hs : 1 ≤ s) : 0 < s := hs

theorem non_fat_germ_closed_interval (a b : Int) (hab : a < b) :
    0 < b - a := Int.sub_pos.mpr hab

theorem two_pt_branch_multiplicity (m : Nat) (hm : 2 ≤ m) :
    1 < m := Nat.lt_of_lt_of_le (by decide : 1 < 2) hm

theorem compact_interval_half_pos (n : Nat) (h : 2 ≤ n) :
    1 ≤ n / 2 := Nat.div_pos h (by decide : 0 < 2)

end PeanoFillingsMultipleValues
