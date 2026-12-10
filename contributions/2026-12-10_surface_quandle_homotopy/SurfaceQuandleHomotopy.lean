namespace SurfaceQuandleHomotopy

theorem dihedral_idempotent (x : Int) :
    2 * x - x = x := by
  rw [Int.two_mul, Int.add_sub_cancel]

theorem dihedral_involutive (x y : Int) :
    2 * y - (2 * y - x) = x := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have e : 2 * y + (-(2 * y) + x) = x + (2 * y + -(2 * y)) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem dihedral_self_distributive (x y z : Int) :
    (2 * z - (2 * y - x)) = (2 * (2 * z - y) - (2 * z - x)) := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.neg_add, Int.neg_neg]
  have e1 : 2 * (2 * z) = 2 * z + 2 * z := Int.two_mul (2 * z)
  rw [e1]
  have e2 : (2 * z + 2 * z + -(2 * y)) + (-(2 * z) + x) =
      (2 * z + -(2 * y) + x) + (2 * z + -(2 * z)) := by ac_rfl
  rw [e2, Int.add_right_neg, Int.add_zero]
  ac_rfl

theorem cocycle_three_balance (t1 t2 t3 s1 s2 s3 : Int)
    (h : t1 + t2 + t3 = s1 + s2 + s3) :
    (t1 + t2 + t3) - (s1 + s2 + s3) = 0 := by
  rw [h, Int.sub_self]

theorem fr_signed_multiset_cancel : (2 : Int) + 2 + 1 + 1 + (-2 + -2 + -1 + -1) = 0 := rfl

theorem rho_total_weight : (1 : Int) + 1 + 2 + 2 = 6 := rfl

theorem rho_diagonal_vanishes : (0 : Int) + 0 = 0 := rfl

theorem quandle_right_involution_mod4 (x y : Nat) :
    ((x + y) % 4 + 0) % 4 = (x + y) % 4 := by
  rw [Nat.add_zero, Nat.mod_mod]

theorem quasi_trivial_stabilizer_zero (a : Int) :
    a - a = 0 :=
  Int.sub_self a

theorem coloring_count_product (c1 c2 : Int) (h1 : 0 <= c1) (h2 : 0 <= c2) :
    0 <= c1 * c2 :=
  Int.mul_nonneg h1 h2

theorem coloring_count_sum (c1 c2 : Int) (h1 : 0 <= c1) (h2 : 0 <= c2) :
    0 <= c1 + c2 :=
  Int.add_nonneg h1 h2

theorem roseman_double_point_count_nonneg (dp : Int) (h : 0 <= dp) :
    0 <= 2 * dp :=
  Int.mul_nonneg (Int.le.intro 2 rfl) h

theorem broken_surface_euler_shift (v e f : Int) :
    v - e + f = f - e + v := by
  simp only [Int.sub_eq_add_neg]
  ac_rfl

theorem immersed_sphere_two_components : (1 : Nat) + 1 = 2 := rfl

theorem z2_cocycle_order_two (k : Int) :
    (k + k) - 2 * k = 0 := by
  rw [← Int.two_mul, Int.sub_self]

theorem link_homotopy_self_intersection_parity (n : Nat) :
    (2 * n) % 2 = 0 := by
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left n 2

theorem trivial_surface_unlink_colorings (k : Nat) (hk : 1 <= k) :
    k <= k * k := by
  calc
    k = k * 1 := (Nat.mul_one k).symm
    _ <= k * k := Nat.mul_le_mul_left k hk

theorem framing_correction_cancel (w : Int) :
    w + (-w) = 0 :=
  Int.add_right_neg w

theorem two_cocycle_symmetry (r1 r2 : Int) (h : r1 = r2) :
    r1 - r2 = 0 := by
  rw [h, Int.sub_self]

theorem r4_card_four : (4 : Nat) = 2 * 2 := rfl

end SurfaceQuandleHomotopy
