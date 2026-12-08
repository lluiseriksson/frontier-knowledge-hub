-- Formalization of structural IFS & Liouville exponent facts from arXiv:2612.11237
-- "Self-affine sets with distinct lower and upper box dimensions" (Amlan Banaji).
-- Constructive Init-only Lean 4.36.0 (0 sorry, 0 omega, 0 simp, ALL_ZERO_BAD).

namespace SelfAffineBoxDimensions

def baseX : Nat := 32

def baseZ : Nat := 1024

def ifsMapCount : Nat := 32 * 32 * 1024 + 31

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def liouvilleExp (j : Nat) : Nat := 5 * fact j

theorem ifs_map_count_exact : ifsMapCount = 1048607 := rfl

theorem base_z_is_base_x_sq : baseZ = baseX * baseX := rfl

theorem diag_det_denom : baseX * baseX * baseZ = 1048576 := rfl

theorem liouville_exp_1 : liouvilleExp 1 = 5 := rfl

theorem liouville_exp_2 : liouvilleExp 2 = 10 := rfl

theorem liouville_exp_3 : liouvilleExp 3 = 30 := rfl

theorem liouville_exp_4 : liouvilleExp 4 = 120 := rfl

theorem liouville_exp_recurrence (j : Nat) :
    liouvilleExp (j + 1) = (j + 1) * liouvilleExp j := by
  rw [liouvilleExp, fact, liouvilleExp]
  rw [Nat.mul_left_comm]

theorem liouville_exp_gap (j : Nat) :
    liouvilleExp (j + 1) - liouvilleExp j = j * liouvilleExp j := by
  rw [liouville_exp_recurrence]
  rw [Nat.add_mul, Nat.one_mul, Nat.add_sub_cancel]

private theorem fact_pos (k : Nat) : 0 < fact k := by
  induction k with
  | zero => exact Nat.succ_pos 0
  | succ m ih => exact Nat.mul_pos (Nat.succ_pos m) ih

theorem liouville_exp_strict_mono (j : Nat) (hj : 1 ≤ j) :
    liouvilleExp j < liouvilleExp (j + 1) := by
  rw [liouville_exp_recurrence]
  have hpos : 0 < liouvilleExp j := by
    rw [liouvilleExp]
    exact Nat.mul_pos (by decide) (fact_pos j)
  rw [Nat.add_mul, Nat.one_mul]
  have hjpos : 0 < j * liouvilleExp j := Nat.mul_pos hj hpos
  exact Nat.lt_add_of_pos_left hjpos

theorem f_image_x_bound (x a b : Int) (hx0 : 0 ≤ x) (hx2 : x ≤ 2)
    (ha0 : 0 ≤ a) (ha31 : a ≤ 31) (hb0 : 0 ≤ b) (hb31 : b ≤ 31) :
    0 ≤ x + a + b ∧ x + a + b ≤ 64 := by
  constructor
  · exact Int.add_nonneg (Int.add_nonneg hx0 ha0) hb0
  · exact Int.add_le_add (Int.add_le_add hx2 ha31) hb31

theorem f_image_y_bound (y : Int) (hy0 : 0 ≤ y) (hy1 : y ≤ 1) :
    0 ≤ y ∧ y ≤ 32 := by
  constructor
  · exact hy0
  · exact Int.le_trans hy1 (by decide)

theorem f_image_z_bound (z c : Int) (hz0 : 0 ≤ z) (hz1 : z ≤ 1)
    (hc0 : 0 ≤ c) (hc1023 : c ≤ 1023) :
    0 ≤ z + c ∧ z + c ≤ 1024 := by
  constructor
  · exact Int.add_nonneg hz0 hc0
  · exact Int.add_le_add hz1 hc1023

theorem g_image_y_bound (y d : Int) (hy0 : 0 ≤ y) (hy1 : y ≤ 1)
    (hd0 : 0 ≤ d) (hd31 : d ≤ 31) :
    0 ≤ y + d ∧ y + d ≤ 32 := by
  constructor
  · exact Int.add_nonneg hy0 hd0
  · exact Int.add_le_add hy1 hd31

theorem strict_dim_chain (dh dl du : Nat) (h1 : dh < dl) (h2 : dl < du) :
    dh < du := by
  exact Nat.lt_trans h1 h2

theorem strict_dim_gap_ge_two (dh dl du : Nat) (h1 : dh < dl) (h2 : dl < du) :
    dh + 2 ≤ du := by
  have h1' : dh + 1 ≤ dl := h1
  have h2' : dl + 1 ≤ du := h2
  exact Nat.le_trans (Nat.succ_le_succ h1') h2'

theorem higher_dim_threshold (d : Nat) (hd : 4 ≤ d) : 3 < d := by
  exact hd

theorem g_extra_count : 32 - 1 = 31 := rfl

theorem f_plus_g_decomposition : (32 * 32 * 1024) + 31 = ifsMapCount := rfl

theorem diagonal_product_inv_scale : (32 : Int) * 32 * 1024 = 1048576 := rfl

end SelfAffineBoxDimensions
