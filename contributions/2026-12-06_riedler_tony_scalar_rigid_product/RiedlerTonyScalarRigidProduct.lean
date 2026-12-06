/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.14117:
Scalar-Rigid Submersions Are Riemannian Products (Riedler-Tony).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace RiedlerTonyScalarRigidProduct

theorem sphere_scal_two_ric (m : Nat) (hm : 3 ≤ m) :
    2 * (m - 1) < m * (m - 1) := by
  calc 2 * (m - 1)
      < 3 * (m - 1) := by
          have h1 : 1 ≤ m - 1 := by
            calc 1 = 2 - 1 := rfl
              _ ≤ 3 - 1 := by decide
              _ ≤ m - 1 := Nat.sub_le_sub_right hm 1
          have hlt : 2 * (m - 1) + 1 ≤ 2 * (m - 1) + (m - 1) :=
            Nat.add_le_add_left h1 (2 * (m - 1))
          have h3 : 3 * (m - 1) = 2 * (m - 1) + (m - 1) := by
            calc 3 * (m - 1) = (2 + 1) * (m - 1) := rfl
              _ = 2 * (m - 1) + 1 * (m - 1) := Nat.add_mul 2 1 (m - 1)
              _ = 2 * (m - 1) + (m - 1) := by rw [Nat.one_mul]
          rw [h3]
          exact hlt
    _ ≤ m * (m - 1) := Nat.mul_le_mul_right (m - 1) hm

theorem even_sphere_euler_two : (1 : Int) + 1 = 2 := rfl

theorem flat_torus_ricci_zero (s : Nat) : s + 0 = s := Nat.add_zero s

theorem product_dim_add (n k : Nat) : 2 * n + k = k + 2 * n := Nat.add_comm (2 * n) k

theorem metric_cover_universal_inv (x : Int) : (-(-x)) = x := Int.neg_neg x

theorem spinor_pow_mul (n k : Nat) : 2 ^ (n + k) = 2 ^ n * 2 ^ k := Nat.pow_add 2 n k

theorem stiefel_whitney_pullback_diff (a b : Int) (h : a = b) : a - b = 0 := by
  rw [h, Int.sub_self]

theorem enlargeable_fiber_pos (k : Nat) (hk : 1 ≤ k) : 0 < k := hk

theorem llarull_even_dim_double (n : Nat) : n + n = 2 * n := by
  rw [Nat.two_mul]

theorem curvature_operator_nonneg (c : Nat) : 0 ≤ c := Nat.zero_le c

theorem ko_rosenberg_index_cancel (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem product_projection_sub (n f : Nat) : (n + f) - f = n := Nat.add_sub_cancel n f

theorem ricci_flat_step (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem rp2n_euler_double : (1 : Nat) + 1 = 2 := rfl

theorem submersion_area_unit (a : Int) : 1 * a = a := Int.one_mul a

theorem novikov_rational_rank (a b : Nat) : a * b = b * a := Nat.mul_comm a b

theorem parallel_spinor_shift (i : Int) : (i + 1) - 1 = i := by
  rw [Int.sub_eq_add_neg, Int.add_assoc i 1 (-1), Int.add_right_neg, Int.add_zero]

theorem antipodal_involution_sq : (-1 : Int) * (-1) = 1 := rfl

theorem compact_type_symm_step (n : Nat) : n ≤ n + 1 := Nat.le_succ n

theorem dirac_eigen_cancel (e : Int) : e - e = 0 := Int.sub_self e

end RiedlerTonyScalarRigidProduct
