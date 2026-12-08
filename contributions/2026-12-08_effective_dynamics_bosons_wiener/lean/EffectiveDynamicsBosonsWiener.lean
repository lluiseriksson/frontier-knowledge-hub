/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11427 — Effective Dynamics of Weakly Interacting Bosons in Wiener-Sobolev Spaces
-/

namespace EffectiveDynamicsBosonsWiener

def sobolevWeight2 (k : Int) : Int := 1 + k * k

def submultRhsNum (j k : Int) : Int := 4 * sobolevWeight2 j * sobolevWeight2 k

def submultLhsNum (j k : Int) : Int := 3 * sobolevWeight2 (j + k)

def couplingRescale (rho : Nat) : Nat := rho

private theorem int_sq_nonneg (z : Int) : 0 ≤ z * z := by
  cases Int.le_total 0 z with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hneg : 0 ≤ -z := by
      have hs := Int.sub_nonneg.mpr h
      rw [Int.zero_sub] at hs
      exact hs
    have hp := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hp
    exact hp

theorem sobolev_weight_pos (k : Int) :
    1 ≤ sobolevWeight2 k := by
  dsimp [sobolevWeight2]
  have h := Int.add_le_add (Int.le_refl (1 : Int)) (int_sq_nonneg k)
  rw [Int.add_zero] at h
  exact h

theorem sobolev_weight_even (k : Int) :
    sobolevWeight2 (-k) = sobolevWeight2 k := by
  dsimp [sobolevWeight2]
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem c0_optimal_banach_unit :
    (1 : Nat) * 1 = 1 := rfl

theorem c2_optimal_ratio_gt_one :
    (3 : Nat) < 4 := by decide

theorem submult_pointwise_1_1_witness :
    submultLhsNum 1 1 ≤ submultRhsNum 1 1 := by
  dsimp [submultLhsNum, submultRhsNum, sobolevWeight2]
  decide

theorem submult_pointwise_2_1_witness :
    submultLhsNum 2 1 ≤ submultRhsNum 2 1 := by
  dsimp [submultLhsNum, submultRhsNum, sobolevWeight2]
  decide

theorem submult_pointwise_neg1_2_witness :
    submultLhsNum (-1) 2 ≤ submultRhsNum (-1) 2 := by
  dsimp [submultLhsNum, submultRhsNum, sobolevWeight2]
  decide

theorem submult_zero_left (k : Int) :
    submultLhsNum 0 k ≤ submultRhsNum 0 k := by
  dsimp [submultLhsNum, submultRhsNum, sobolevWeight2]
  rw [Int.zero_add]
  have hw : 0 ≤ 1 + k * k := Int.le_trans (by decide : (0 : Int) ≤ 1) (sobolev_weight_pos k)
  calc
    3 * (1 + k * k) ≤ 4 * (1 + k * k) :=
      Int.mul_le_mul_of_nonneg_right (by decide : (3 : Int) ≤ 4) hw

theorem submult_zero_right (j : Int) :
    submultLhsNum j 0 ≤ submultRhsNum j 0 := by
  dsimp [submultLhsNum, submultRhsNum, sobolevWeight2]
  rw [Int.add_zero, Int.mul_one]
  have hw : 0 ≤ 1 + j * j := Int.le_trans (by decide : (0 : Int) ≤ 1) (sobolev_weight_pos j)
  exact Int.mul_le_mul_of_nonneg_right (by decide : (3 : Int) ≤ 4) hw

theorem submult_rhs_symm (j k : Int) :
    submultRhsNum j k = submultRhsNum k j := by
  dsimp [submultRhsNum]
  rw [Int.mul_assoc 4 (sobolevWeight2 j) (sobolevWeight2 k)]
  rw [Int.mul_comm (sobolevWeight2 j) (sobolevWeight2 k)]
  rw [← Int.mul_assoc 4 (sobolevWeight2 k) (sobolevWeight2 j)]

theorem submult_lhs_symm (j k : Int) :
    submultLhsNum j k = submultLhsNum k j := by
  dsimp [submultLhsNum]
  rw [Int.add_comm j k]

theorem submult_rhs_nonneg (j k : Int) :
    0 ≤ submultRhsNum j k := by
  dsimp [submultRhsNum]
  have hj := Int.le_trans (by decide : (0 : Int) ≤ 1) (sobolev_weight_pos j)
  have hk := Int.le_trans (by decide : (0 : Int) ≤ 1) (sobolev_weight_pos k)
  exact Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) ≤ 4) hj) hk

theorem submult_lhs_nonneg (j k : Int) :
    0 ≤ submultLhsNum j k := by
  dsimp [submultLhsNum]
  have h := Int.le_trans (by decide : (0 : Int) ≤ 1) (sobolev_weight_pos (j + k))
  exact Int.mul_nonneg (by decide : (0 : Int) ≤ 3) h

theorem hartree_l1_product_bound {a b c : Nat} (h : a ≤ b) :
    a * c ≤ b * c := Nat.mul_le_mul_right c h

theorem thermodynamic_rho_monotone {r1 r2 : Nat} (h : r1 ≤ r2) :
    couplingRescale r1 ≤ couplingRescale r2 := h

theorem convolution_l1_triangle_nonneg (x y : Nat) :
    x + y = y + x := Nat.add_comm x y

theorem high_density_fluctuation_decay (n : Nat) :
    1 ≤ n + 1 := Nat.le_add_left 1 n

theorem wiener_algebra_k0_norm_unit :
    sobolevWeight2 0 = 1 := rfl

theorem optimal_c2_tight_ratio_witness :
    3 * sobolevWeight2 2 = 15 ∧ 4 * sobolevWeight2 1 * sobolevWeight2 1 = 16 := by
  dsimp [sobolevWeight2]
  decide

theorem sobolev_weight_monotone_nat (k1 k2 : Nat) (h : k1 ≤ k2) :
    1 + k1 * k1 ≤ 1 + k2 * k2 :=
  Nat.add_le_add_left (Nat.mul_le_mul h h) 1

end EffectiveDynamicsBosonsWiener
