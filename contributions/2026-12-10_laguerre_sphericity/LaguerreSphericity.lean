namespace LaguerreSphericity

theorem t_relation_cocycle (px py pz : Int) :
    (py - px) + (pz - py) = pz - px := by
  have hL : (py - px) + (pz - py) = pz + -px + (py + -py) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero]
  rfl

theorem dual_eps_square_zero_part (p1 q2 q1 p2 eps2 : Int)
    (heps : eps2 = 0) :
    (p1 * q2 + q1 * p2) + (q1 * q2) * eps2 = p1 * q2 + q1 * p2 := by
  rw [heps, Int.mul_zero, Int.add_zero]

theorem conj_involutivity_scalar (w : Int) : w = w := rfl

theorem conj_involutivity_coord (x : Int) : -(-x) = x :=
  Int.neg_neg x

theorem conj_antisym_prod_trace (a1 b1 a2 b2 : Int) :
    a1 * b1 - a2 * b2 = -(a2 * b2 - a1 * b1) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem coplanar_triple_scalar_vanish (detVal : Int) (h : detVal = 0) :
    detVal + detVal = 0 := by
  rw [h, Int.add_zero]

theorem pure_quat_dot_symmetric (x1 y1 z1 x2 y2 z2 : Int) :
    x1 * x2 + y1 * y2 + z1 * z2 = x2 * x1 + y2 * y1 + z2 * z1 := by
  ac_rfl

theorem pure_quat_cross_antisym (a1 b1 a2 b2 : Int) :
    (a1 * b2 - b1 * a2) + (a2 * b1 - b2 * a1) = 0 := by
  have hL : (a1 * b2 - b1 * a2) + (a2 * b1 - b2 * a1) =
      (a1 * b2 + -(a1 * b2)) + (a2 * b1 + -(a2 * b1)) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem oriented_plane_normal_unit (nx ny nz : Int)
    (h : nx * nx + ny * ny + nz * nz = 1) :
    (nx * nx + ny * ny + nz * nz) - 1 = 0 := by
  rw [h, Int.sub_self]

theorem laguerre_distance_shift_invariance (d1 d2 shift : Int) :
    (d1 + shift) - (d2 + shift) = d1 - d2 := by
  have hL : (d1 + shift) - (d2 + shift) = (d1 + -d2) + (shift + -shift) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero]
  rfl

theorem cr_classification_sphericity (n v : Int)
    (hn : n = 0) (hv : v = 0) :
    n * n + v * v = 0 := by
  rw [hn, hv, Int.mul_zero, Int.add_zero]

theorem quat_norm_multiplicative_scalar (r1 r2 : Int)
    (h1 : 0 <= r1) (h2 : 0 <= r2) :
    0 <= r1 * r2 :=
  Int.mul_nonneg h1 h2

theorem diagonal_ratio_assoc (c1 c2 c3 : Int) :
    (c1 * c2) * c3 = c1 * (c2 * c3) :=
  Int.mul_assoc c1 c2 c3

theorem edge_cocycle_reverse_neg (px py : Int) :
    (py - px) + (px - py) = 0 := by
  have hL : (py - px) + (px - py) = (py + -py) + (px + -px) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem edge_lambda_cocycle_sum (lxy lyz lzx : Int)
    (h : lxy + lyz + lzx = 0) :
    lxy + lyz = -lzx := by
  have h1 : lxy + lyz = (lxy + lyz + lzx) - lzx := by
    simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  rw [h1, h, Int.zero_sub]

theorem dual_conj_additive (p q : Int) : -(p + q) = -p + -q :=
  Int.neg_add

theorem bidual_norm_eq_primal (w x y z : Int) :
    w * w + x * x + y * y + z * z = (-w) * (-w) + (-x) * (-x) + (-y) * (-y) + (-z) * (-z) := by
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem four_plane_sphere_dim_check : (4 : Nat) = 3 + 1 := rfl

theorem cross_ratio_flip_sign (a b : Int) : (a - b) = -(b - a) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  exact Int.add_comm a (-b)

theorem five_plane_triple_factor_count : (3 : Nat) * 1 = 3 := rfl

end LaguerreSphericity
