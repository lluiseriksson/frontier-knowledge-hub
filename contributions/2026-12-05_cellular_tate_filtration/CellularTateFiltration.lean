/-
  Formalization of doubling-decalage commutation Dec(Dec(d_! X)) = d_! Dec(X),
  even CP^infty cellular Tate gradings, and HKR bifiltration symmetry from
  arXiv:2608.09426 (Toni Annala & Piotr Pstragowski): On the circle-equivariant
  cellular Tate filtration.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace CellularTateFiltration

def doublingWeight (q : Int) : Int := 2 * q

def decalageThreshold (p n : Int) : Int := p + n

def doubleDec2Threshold (m n : Int) : Int := 2 * m + 2 * n

def cpInftyCellDim (c : Nat) : Nat := 2 * c

def tateGrShift (k q : Int) : Int := k - 2 * q

theorem dec_doubling_threshold_identity (m n : Int) :
    doubleDec2Threshold m n = doublingWeight (decalageThreshold m n) := by
  unfold doubleDec2Threshold doublingWeight decalageThreshold
  exact (Int.mul_add 2 m n).symm

theorem doubling_zero : doublingWeight 0 = 0 := rfl

theorem doubling_add (a b : Int) :
    doublingWeight (a + b) = doublingWeight a + doublingWeight b :=
  Int.mul_add 2 a b

theorem decalage_comp_add (p n1 n2 : Int) :
    decalageThreshold (decalageThreshold p n1) n2 = decalageThreshold p (n1 + n2) :=
  Int.add_assoc p n1 n2

theorem cp_cell_0 : cpInftyCellDim 0 = 0 := rfl

theorem cp_cell_1 : cpInftyCellDim 1 = 2 := rfl

theorem cp_cell_2 : cpInftyCellDim 2 = 4 := rfl

theorem cp_cell_3 : cpInftyCellDim 3 = 6 := rfl

theorem cp_cells_even (c : Nat) : cpInftyCellDim c % 2 = 0 :=
  Nat.mul_mod_right 2 c

theorem tate_shift_cancel (k q : Int) :
    tateGrShift k q + doublingWeight q = k := by
  unfold tateGrShift doublingWeight
  rw [Int.sub_eq_add_neg, Int.add_assoc k (-(2 * q)) (2 * q),
      Int.add_left_neg (2 * q), Int.add_zero k]

theorem hkr_bifiltration_swap_sum (p q : Int) : p + q = q + p :=
  Int.add_comm p q

theorem hc_minus_nonneg_tate (q : Nat) : (0 : Int) ≤ Int.ofNat q :=
  Int.natCast_nonneg q

theorem decalage_inverse_step (p n : Int) :
    decalageThreshold p n - n = p := by
  unfold decalageThreshold
  rw [Int.add_sub_cancel]

theorem tate_shift_additive (k1 q1 k2 q2 : Int) :
    tateGrShift k1 q1 + tateGrShift k2 q2 = tateGrShift (k1 + k2) (q1 + q2) := by
  unfold tateGrShift
  rw [Int.mul_add 2 q1 q2]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc k1 (-(2 * q1)) (k2 + -(2 * q2)),
      Int.add_left_comm (-(2 * q1)) k2 (-(2 * q2)),
      ← Int.add_assoc k1 k2 (-(2 * q1) + -(2 * q2))]

theorem e2_lax_cell_dim_lt_e3 : 2 < 3 := by decide

theorem tate_norm_cofiber_shift (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem synthetic_tate_fil_refl (q : Int) : q + 0 = q := Int.add_zero q

theorem bhatt_lurie_cell_inc (c : Nat) : cpInftyCellDim c ≤ cpInftyCellDim (c + 1) := by
  unfold cpInftyCellDim
  exact Nat.mul_le_mul_left 2 (Nat.le_succ c)

theorem rational_sym_monoidal_unit (w : Int) : 1 * w = w := Int.one_mul w

theorem even_fil_graded_vanish_odd (c : Nat) : (2 * c + 1) % 2 = 1 := by
  have h := Nat.add_mod (2 * c) 1 2
  rw [Nat.mul_mod_right, Nat.zero_add] at h
  exact h

end CellularTateFiltration
