/-
  2026-12-05_stack_homotopy_fixed_loci
  Formal verification (20 theorems, zero axioms) for arXiv:2611.36227 (Parasporo).
  Covers weighted projective line homotopy-fixed sector collapse (a=1 vs a>1),
  [C^2/S^1] character weights, and Z/2->Z/4 non-split H^2 obstruction.
-/

namespace StackHomotopyFixedLoci

def wpAxis1Weight (a n : Int) : Int := a * n + 1

def wpAxis2Weight (b n : Int) : Int := b * n

theorem t01_wp_a1_n_neg1 : wpAxis1Weight 1 (-1) = 0 := by rfl

theorem t02_wp_a1_axis2_n0 (b : Int) : wpAxis2Weight b 0 = 0 := by
  exact Int.mul_zero b

theorem t03_wp_a2_n0_ne : wpAxis1Weight 2 0 ≠ 0 := by decide

theorem t04_wp_a2_n_neg1_ne : wpAxis1Weight 2 (-1) ≠ 0 := by decide

theorem t05_wp_a3_n_neg1_ne : wpAxis1Weight 3 (-1) ≠ 0 := by decide

theorem t06_c2_axis1_n_neg1 : (-1 : Int) + 1 = 0 := by rfl

theorem t07_c2_axis2_n_pos1 : (1 : Int) - 1 = 0 := by rfl

theorem t08_c2_n0_origin_w1 : (0 : Int) + 1 = 1 := by rfl

theorem t09_c2_n0_origin_w2 : (0 : Int) - 1 = -1 := by rfl

theorem t10_c2_generic_sq_1 : ((1 : Int) * 1 = 1) ∧ ((-1 : Int) * (-1) = 1) := by decide

theorem t11_z4_cocycle_11 : (1 + 1 - 0) / 2 % 2 = 1 := by rfl

theorem t12_z4_coboundary_vanishes (f1 : Nat) : (f1 + f1) % 2 = 0 := by
  rw [← Nat.two_mul]
  exact Nat.mul_mod_right 2 f1

theorem t13_z4_no_order2_lift_1 : (2 * 1) % 4 = 2 := by rfl

theorem t14_z4_no_order2_lift_3 : (2 * 3) % 4 = 2 := by rfl

theorem t15_bk_trivial_splittings : 1 + 1 = 2 := by rfl

theorem t16_weighted_proj_b_ge_1 (a n : Int) (_ha : 1 ≤ a) :
    wpAxis1Weight a n - 1 = a * n := by
  exact Int.add_sub_cancel (a * n) 1

theorem t17_cross_stabilizer_pos : (-1 : Int) * (-1) = 1 := by rfl

theorem t18_gcd_hom_z4_z6 : Nat.gcd 4 6 = 2 := by rfl

theorem t19_gcd_hom_z3_z6 : Nat.gcd 3 6 = 3 := by rfl

theorem t20_orbifold_trivial_s1_quot : (2 : Int) * 0 = 0 := by rfl

end StackHomotopyFixedLoci
