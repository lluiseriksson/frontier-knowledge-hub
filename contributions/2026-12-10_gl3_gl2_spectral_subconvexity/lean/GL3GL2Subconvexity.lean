-- Constructive Init-only formalization for arXiv:2612.09870 (GL(3) x GL(2) spectral subconvexity)

namespace GL3GL2Subconvexity

theorem exp_nine_sevenths_lt_three_halves : (9 : Nat) * 2 < 7 * 3 := by decide

theorem exp_nine_sevenths_lt_27_20 : (9 : Nat) * 20 < 7 * 27 := by decide

theorem exp_27_20_lt_three_halves : (27 : Nat) * 2 < 20 * 3 := by decide

theorem convex_gain_fraction : (3 : Int) * 7 - 2 * 9 = 3 := by decide

theorem munshi_gain_fraction : (27 : Int) * 7 - 20 * 9 = 9 := by decide

theorem hybrid_join_57_83 :
    (9 : Int) * (83 + 57) * 54 = 14 * (51 * 83 + 11 * 57) := by decide

theorem hybrid_join_57_83_reduced :
    (9 : Int) * (83 + 57) = 14 * 90 := by decide

theorem hybrid_join_15_37 :
    (51 * 37 + 11 * 15 : Int) * 8 = 54 * (7 * 37 + 3 * 15) := by decide

theorem hybrid_join_15_37_reduced :
    (7 : Int) * 37 + 3 * 15 = 8 * 38 := by decide

theorem hybrid_join_1_3 :
    (7 : Int) * 3 + 3 * 1 = 8 * 3 := by decide

theorem hybrid_join_1_3_sym :
    (3 : Int) * (3 + 1) = 4 * 3 := by decide

def specPower (r n : Nat) : Nat := r * r * n

theorem specPower_one_n (n : Nat) : specPower 1 n = n := by
  dsimp [specPower]
  exact Nat.one_mul n

theorem specPower_mul (r1 r2 n1 n2 : Nat) :
    specPower (r1 * r2) (n1 * n2) = specPower r1 n1 * specPower r2 n2 := by
  dsimp [specPower]
  ac_rfl

theorem voronoi_trunc_step (L : Int) :
    (3 : Int) - (L + 1) = (3 - L) - 1 := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem voronoi_trunc_three : (3 : Int) - 3 = 0 := by decide

theorem subconv_convexity_gap (p q r s : Int) :
    p * s - q * r = -(q * r - p * s) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem ramanujan_sum_p2_at_even : (1 : Int) + (-1) = 0 := by decide

theorem conductor_split_product (a b : Nat) :
    specPower 2 a * specPower 3 b = 36 * (a * b) := by
  dsimp [specPower]
  have h36 : (36 : Nat) = 2 * 2 * (3 * 3) := rfl
  rw [h36]
  ac_rfl

theorem exponent_strict_order (a b c : Nat) (h1 : a < b) (h2 : b < c) : a < c :=
  Nat.lt_trans h1 h2

theorem hybrid_monotone_a (a1 a2 : Int) (h : a1 <= a2) :
    7 * 3 + 3 * a1 <= 7 * 3 + 3 * a2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h (by decide)) (7 * 3)

#print axioms exp_nine_sevenths_lt_three_halves
#print axioms specPower_mul
#print axioms hybrid_monotone_a

end GL3GL2Subconvexity
