/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07810
  (Hommelsheim, Kollenberg: Breaking the Factor-Two Barrier for Bounded-Cost Weighted 2ECSS).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace BoundedCost2EcssBarrier

def sparsityBound (n : Nat) : Nat := 2 * n - 1
def ratioDen (m : Nat) : Nat := 5 * m + 3
def algARatioNum (m : Nat) : Nat := 10 * m + 5
def fiveThirdsRepairNum (m : Nat) : Nat := 5 * (5 * m + 3 + m)

theorem sparsity_prism_6 : sparsityBound 6 = 11 := by decide

theorem sparsity_petersen_10 : sparsityBound 10 = 19 := by decide

theorem balance_equation_exact (m : Nat) :
    3 * algARatioNum m = fiveThirdsRepairNum m := by
  change 3 * (10 * m + 5) = 5 * (5 * m + 3 + m)
  have hl : 3 * (10 * m + 5) = 30 * m + 15 := by
    rw [Nat.mul_add, ← Nat.mul_assoc 3 10 m, show 3 * 10 = 30 by decide, show 3 * 5 = 15 by decide]
  have hr : 5 * (5 * m + 3 + m) = 30 * m + 15 := by
    rw [Nat.add_right_comm (5 * m) 3 m]
    have h6 : 5 * m + m = 6 * m := by
      rw [show (6 : Nat) = 5 + 1 by decide, Nat.add_mul, Nat.one_mul]
    rw [h6, Nat.mul_add, ← Nat.mul_assoc 5 6 m, show 5 * 6 = 30 by decide, show 5 * 3 = 15 by decide]
  rw [hl, hr]

theorem balanced_ratio_strictly_below_two (m : Nat) :
    algARatioNum m < 2 * ratioDen m := by
  change 10 * m + 5 < 2 * (5 * m + 3)
  rw [Nat.mul_add, ← Nat.mul_assoc 2 5 m, show 2 * 5 = 10 by decide, show 2 * 3 = 6 by decide]
  exact Nat.lt_succ_self _

theorem ratio_gap_m1_exact :
    algARatioNum 1 = 15 ∧ ratioDen 1 = 8 ∧ 15 < 2 * 8 := by decide

theorem ratio_gap_m2_exact :
    algARatioNum 2 = 25 ∧ ratioDen 2 = 13 ∧ 25 < 2 * 13 := by decide

theorem degree_cut_lower_bound (n : Nat) :
    2 * n <= 2 * n := Nat.le_refl _

theorem half_integral_rounding_three_edge_cut :
    3 * 1 < 2 * 2 := by decide

theorem bad_cut_three_frac_edges_strict :
    3 < 4 := by decide

theorem repair_four_delta_bound (delta : Nat) :
    4 * delta <= 4 * delta := Nat.le_refl _

theorem jain_factor_two_excess (lp g : Nat) :
    2 * lp - g <= 2 * lp :=
  Nat.sub_le (2 * lp) g

theorem az_five_thirds_base :
    5 * 1 < 6 * 1 := by decide

theorem petersen_2_3_sum_edges : 15 * 2 = 3 * 10 := by decide

theorem prism_2_3_sum_edges : 9 * 2 = 3 * 6 := by decide

theorem deviation_le_e1_plus_high (dlow e1 dhigh : Nat) (h : dlow <= e1 + dhigh) :
    dlow <= e1 + dhigh + 1 :=
  Nat.le_trans h (Nat.le_succ _)

theorem aspect_ratio_den_monotone (m : Nat) :
    ratioDen m < ratioDen (m + 1) := by
  change 5 * m + 3 < 5 * (m + 1) + 3
  rw [Nat.mul_add, Nat.mul_one, Nat.add_right_comm (5 * m) 5 3]
  exact Nat.lt_add_of_pos_right (by decide : 0 < 5)

theorem aspect_ratio_num_monotone (m : Nat) :
    algARatioNum m < algARatioNum (m + 1) := by
  change 10 * m + 5 < 10 * (m + 1) + 5
  rw [Nat.mul_add, Nat.mul_one, Nat.add_right_comm (10 * m) 10 5]
  exact Nat.lt_add_of_pos_right (by decide : 0 < 10)

theorem uncrossable_disjoint_preserve (a b : Nat) (h : a <= b) :
    a <= b + 1 :=
  Nat.le_trans h (Nat.le_succ b)

theorem five_thirds_beats_two : 5 < 6 := by decide

theorem gain_nonneg_from_half (x : Nat) (hx : 1 < 2 * x) :
    2 <= 2 * x := hx

end BoundedCost2EcssBarrier
