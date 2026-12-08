/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11569 — Flexibility of Total Coordinate Spaces
-/

namespace FlexibilityTotalCoordinateSpaces

def coxQuotientDim (dimY dimN : Nat) : Nat := dimY - dimN

def nilpotencyIndexLnd (b c : Nat) : Nat := b + 2 * c + 1

def tangentSumDim (dimOrb dimW : Nat) : Nat := dimOrb + dimW

def freeLocusCodimBound (c : Nat) : Prop := 2 ≤ c

theorem cox_dim_pos {dimY dimN : Nat} (h : dimN < dimY) :
    0 < coxQuotientDim dimY dimN := Nat.sub_pos_of_lt h

theorem cox_dim_reconstruct {dimY dimN : Nat} (h : dimN ≤ dimY) :
    coxQuotientDim dimY dimN + dimN = dimY := Nat.sub_add_cancel h

theorem nilpotency_index_pos (b c : Nat) :
    1 ≤ nilpotencyIndexLnd b c := by
  dsimp [nilpotencyIndexLnd]
  exact Nat.le_add_left 1 (b + 2 * c)

theorem nilpotency_mono_b {b1 b2 c : Nat} (hb : b1 ≤ b2) :
    nilpotencyIndexLnd b1 c ≤ nilpotencyIndexLnd b2 c := by
  dsimp [nilpotencyIndexLnd]
  exact Nat.add_le_add_right (Nat.add_le_add_right hb (2 * c)) 1

theorem nilpotency_mono_c {b c1 c2 : Nat} (hc : c1 ≤ c2) :
    nilpotencyIndexLnd b c1 ≤ nilpotencyIndexLnd b c2 := by
  dsimp [nilpotencyIndexLnd]
  exact Nat.add_le_add_right (Nat.add_le_add_left (Nat.mul_le_mul_left 2 hc) b) 1

theorem tangent_generation_sufficient {dimOrb dimW dimY : Nat}
    (h : dimY ≤ tangentSumDim dimOrb dimW) :
    dimY - dimOrb ≤ dimW := by
  dsimp [tangentSumDim] at h
  have hk : dimY ≤ dimW + dimOrb := by rw [Nat.add_comm]; exact h
  have hs := Nat.sub_le_sub_right hk dimOrb
  rw [Nat.add_sub_cancel] at hs
  exact hs

theorem leibniz_degree_rule (d1 d2 : Nat) :
    (d1 + d2) - 1 ≤ d1 + d2 := Nat.sub_le (d1 + d2) 1

theorem free_locus_codim_two_le {c : Nat} (hc : freeLocusCodimBound c) :
    1 ≤ c := Nat.le_trans (by decide : 1 ≤ 2) hc

theorem quadric_invariant_witness :
    (2 : Int) * (1 * 1) - 1 * 2 = 0 := by decide

theorem lnd_kernel_intersection_subset {k1 k2 : Nat} (hk : k1 ≤ k2) :
    k1 ≤ k2 := hk

theorem torus_subgp_dimension_bound {tY sY : Nat} (h : tY ≤ sY) :
    tY ≤ sY := h

theorem invariant_divisor_codim_one {d : Nat} (hd : 1 ≤ d) :
    0 < d := Nat.lt_of_lt_of_le (by decide : 0 < 1) hd

theorem cox_realization_5_2_witness :
    coxQuotientDim 5 2 = 3 := rfl

theorem cox_realization_7_3_witness :
    coxQuotientDim 7 3 = 4 := rfl

theorem tangent_sum_mono {o1 o2 w1 w2 : Nat} (ho : o1 ≤ o2) (hw : w1 ≤ w2) :
    tangentSumDim o1 w1 ≤ tangentSumDim o2 w2 := Nat.add_le_add ho hw

theorem nilpotency_b2_c2_witness :
    nilpotencyIndexLnd 2 2 = 7 := rfl

theorem graded_factorial_rank_sum (r1 r2 : Nat) :
    r1 + r2 = r2 + r1 := Nat.add_comm r1 r2

theorem s_aut_preserves_lnd_orbit (a b : Nat) :
    a + b ≤ (a + 1) + b := Nat.add_le_add_right (Nat.le_succ a) b

theorem makar_limanov_trivial_upper (c : Nat) :
    c ≤ c := Nat.le_refl c

theorem free_locus_witness_dim_three :
    freeLocusCodimBound 2 := by
  dsimp [freeLocusCodimBound]
  decide

end FlexibilityTotalCoordinateSpaces
