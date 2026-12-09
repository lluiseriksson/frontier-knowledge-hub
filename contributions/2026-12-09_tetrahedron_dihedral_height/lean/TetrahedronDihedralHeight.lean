/-
  arXiv:2612.10770 — Tetrahedron Orthogonal Dihedral Projection & Area Bisection Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace TetrahedronDihedralHeight

def dot2 (u1 u2 v1 v2 : Int) : Int := u1 * v1 + u2 * v2
def cross2 (u1 u2 v1 v2 : Int) : Int := u1 * v2 - u2 * v1
def proj1 (d1 d2 h1 h2 : Int) : Int := dot2 h1 h2 h1 h2 * d1 - dot2 d1 d2 h1 h2 * h1
def proj2 (d1 d2 h1 h2 : Int) : Int := dot2 h1 h2 h1 h2 * d2 - dot2 d1 d2 h1 h2 * h2

private theorem sub_add_sub_swap (a b c d : Int) :
    (a - b) + (c - d) = (a + c) - (b + d) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc a (-b) (c + -d), Int.add_comm (-b) (c + -d)]
  rw [Int.add_assoc c (-d) (-b), ← Int.add_assoc a c (-d + -b), Int.add_comm (-d) (-b)]

theorem dot2_symm (u1 u2 v1 v2 : Int) : dot2 u1 u2 v1 v2 = dot2 v1 v2 u1 u2 := by
  unfold dot2
  rw [Int.mul_comm u1 v1, Int.mul_comm u2 v2]

theorem cross2_diag (u1 u2 : Int) : cross2 u1 u2 u1 u2 = 0 := by
  unfold cross2
  rw [Int.mul_comm u2 u1, Int.sub_self]

theorem cross2_skew (u1 u2 v1 v2 : Int) :
    cross2 u1 u2 v1 v2 = -(cross2 v1 v2 u1 u2) := by
  unfold cross2
  rw [Int.neg_sub, Int.mul_comm v1 u2, Int.mul_comm v2 u1]

theorem cross2_scale_left (k u1 u2 v1 v2 : Int) :
    cross2 (k * u1) (k * u2) v1 v2 = k * cross2 u1 u2 v1 v2 := by
  unfold cross2
  rw [Int.mul_assoc k u1 v2, Int.mul_assoc k u2 v1, Int.mul_sub]

theorem cross2_scale_right (k u1 u2 v1 v2 : Int) :
    cross2 u1 u2 (k * v1) (k * v2) = k * cross2 u1 u2 v1 v2 := by
  unfold cross2
  rw [← Int.mul_assoc u1 k v2, Int.mul_comm u1 k, Int.mul_assoc k u1 v2]
  rw [← Int.mul_assoc u2 k v1, Int.mul_comm u2 k, Int.mul_assoc k u2 v1, Int.mul_sub]

theorem cross2_add_right (u1 u2 a1 a2 b1 b2 : Int) :
    cross2 u1 u2 (a1 + b1) (a2 + b2) = cross2 u1 u2 a1 a2 + cross2 u1 u2 b1 b2 := by
  unfold cross2
  rw [Int.mul_add u1 a2 b2, Int.mul_add u2 a1 b1, sub_add_sub_swap]

theorem proj_orthogonal_to_edge (d1 d2 h1 h2 : Int) :
    dot2 (proj1 d1 d2 h1 h2) (proj2 d1 d2 h1 h2) h1 h2 = 0 := by
  unfold dot2 proj1 proj2
  rw [Int.sub_mul, Int.sub_mul, sub_add_sub_swap]
  unfold dot2
  rw [Int.mul_assoc (h1 * h1 + h2 * h2) d1 h1, Int.mul_assoc (h1 * h1 + h2 * h2) d2 h2]
  rw [Int.mul_assoc (d1 * h1 + d2 * h2) h1 h1, Int.mul_assoc (d1 * h1 + d2 * h2) h2 h2]
  rw [← Int.mul_add (h1 * h1 + h2 * h2) (d1 * h1) (d2 * h2)]
  rw [← Int.mul_add (d1 * h1 + d2 * h2) (h1 * h1) (h2 * h2)]
  rw [Int.mul_comm (h1 * h1 + h2 * h2) (d1 * h1 + d2 * h2), Int.sub_self]

theorem proj1_eq_neg_h2_cross (d1 d2 h1 h2 : Int) :
    proj1 d1 d2 h1 h2 = -(h2 * cross2 h1 h2 d1 d2) := by
  unfold proj1 dot2 cross2
  rw [Int.add_mul (h1 * h1) (h2 * h2) d1, Int.add_mul (d1 * h1) (d2 * h2) h1]
  have ha : h1 * h1 * d1 = d1 * h1 * h1 := by
    rw [Int.mul_assoc h1 h1 d1, Int.mul_comm h1 d1, ← Int.mul_assoc h1 d1 h1, Int.mul_comm h1 d1]
  rw [ha]
  have hs1 : d1 * h1 * h1 + h2 * h2 * d1 - (d1 * h1 * h1 + d2 * h2 * h1) =
      h2 * h2 * d1 - d2 * h2 * h1 := by
    rw [Int.sub_eq_add_neg, Int.neg_add]
    rw [Int.add_assoc (d1 * h1 * h1) (h2 * h2 * d1) (-(d1 * h1 * h1) + -(d2 * h2 * h1))]
    rw [Int.add_comm (-(d1 * h1 * h1)) (-(d2 * h2 * h1))]
    rw [Int.add_comm (d1 * h1 * h1) (h2 * h2 * d1 + (-(d2 * h2 * h1) + -(d1 * h1 * h1)))]
    rw [← Int.add_assoc (h2 * h2 * d1) (-(d2 * h2 * h1)) (-(d1 * h1 * h1))]
    rw [Int.add_assoc (h2 * h2 * d1 + -(d2 * h2 * h1)) (-(d1 * h1 * h1)) (d1 * h1 * h1)]
    rw [Int.add_left_neg, Int.add_zero, ← Int.sub_eq_add_neg]
  rw [hs1, Int.mul_sub h2 (h1 * d2) (h2 * d1), Int.neg_sub]
  rw [Int.mul_assoc h2 h2 d1, ← Int.mul_assoc h2 h1 d2, Int.mul_comm h2 h1]
  rw [Int.mul_comm (h1 * h2) d2, Int.mul_comm h1 h2, ← Int.mul_assoc d2 h2 h1]

theorem proj2_eq_h1_cross (d1 d2 h1 h2 : Int) :
    proj2 d1 d2 h1 h2 = h1 * cross2 h1 h2 d1 d2 := by
  unfold proj2 dot2 cross2
  rw [Int.add_mul (h1 * h1) (h2 * h2) d2, Int.add_mul (d1 * h1) (d2 * h2) h2]
  have hb : h2 * h2 * d2 = d2 * h2 * h2 := by
    rw [Int.mul_assoc h2 h2 d2, Int.mul_comm h2 d2, ← Int.mul_assoc h2 d2 h2, Int.mul_comm h2 d2]
  rw [hb, Int.add_comm (h1 * h1 * d2) (d2 * h2 * h2)]
  have hs2 : d2 * h2 * h2 + h1 * h1 * d2 - (d1 * h1 * h2 + d2 * h2 * h2) =
      h1 * h1 * d2 - d1 * h1 * h2 := by
    rw [Int.sub_eq_add_neg, Int.neg_add]
    rw [Int.add_assoc (d2 * h2 * h2) (h1 * h1 * d2) (-(d1 * h1 * h2) + -(d2 * h2 * h2))]
    rw [Int.add_comm (d2 * h2 * h2) (h1 * h1 * d2 + (-(d1 * h1 * h2) + -(d2 * h2 * h2)))]
    rw [← Int.add_assoc (h1 * h1 * d2) (-(d1 * h1 * h2)) (-(d2 * h2 * h2))]
    rw [Int.add_assoc (h1 * h1 * d2 + -(d1 * h1 * h2)) (-(d2 * h2 * h2)) (d2 * h2 * h2)]
    rw [Int.add_left_neg, Int.add_zero, ← Int.sub_eq_add_neg]
  rw [hs2, Int.mul_sub h1 (h1 * d2) (h2 * d1), ← Int.mul_assoc h1 h1 d2]
  rw [← Int.mul_assoc h1 h2 d1, Int.mul_comm (h1 * h2) d1, ← Int.mul_assoc d1 h1 h2]

theorem proj_inner_eq_norm_cross (d1 d2 e1 e2 h1 h2 : Int) :
    dot2 (proj1 d1 d2 h1 h2) (proj2 d1 d2 h1 h2) (proj1 e1 e2 h1 h2) (proj2 e1 e2 h1 h2) =
      dot2 h1 h2 h1 h2 * (cross2 h1 h2 d1 d2 * cross2 h1 h2 e1 e2) := by
  unfold dot2
  rw [proj1_eq_neg_h2_cross d1 d2 h1 h2, proj1_eq_neg_h2_cross e1 e2 h1 h2]
  rw [proj2_eq_h1_cross d1 d2 h1 h2, proj2_eq_h1_cross e1 e2 h1 h2]
  rw [Int.neg_mul_neg]
  have c2 : (h2 * cross2 h1 h2 d1 d2) * (h2 * cross2 h1 h2 e1 e2) =
      (h2 * h2) * (cross2 h1 h2 d1 d2 * cross2 h1 h2 e1 e2) := by
    rw [Int.mul_assoc h2 (cross2 h1 h2 d1 d2) (h2 * cross2 h1 h2 e1 e2)]
    rw [← Int.mul_assoc (cross2 h1 h2 d1 d2) h2 (cross2 h1 h2 e1 e2)]
    rw [Int.mul_comm (cross2 h1 h2 d1 d2) h2]
    rw [Int.mul_assoc h2 (cross2 h1 h2 d1 d2) (cross2 h1 h2 e1 e2)]
    rw [← Int.mul_assoc h2 h2 (cross2 h1 h2 d1 d2 * cross2 h1 h2 e1 e2)]
  have c1 : (h1 * cross2 h1 h2 d1 d2) * (h1 * cross2 h1 h2 e1 e2) =
      (h1 * h1) * (cross2 h1 h2 d1 d2 * cross2 h1 h2 e1 e2) := by
    rw [Int.mul_assoc h1 (cross2 h1 h2 d1 d2) (h1 * cross2 h1 h2 e1 e2)]
    rw [← Int.mul_assoc (cross2 h1 h2 d1 d2) h1 (cross2 h1 h2 e1 e2)]
    rw [Int.mul_comm (cross2 h1 h2 d1 d2) h1]
    rw [Int.mul_assoc h1 (cross2 h1 h2 d1 d2) (cross2 h1 h2 e1 e2)]
    rw [← Int.mul_assoc h1 h1 (cross2 h1 h2 d1 d2 * cross2 h1 h2 e1 e2)]
  rw [c2, c1, ← Int.add_mul (h2 * h2) (h1 * h1), Int.add_comm (h2 * h2) (h1 * h1)]

theorem proj_self_zero_1 (h1 h2 : Int) : proj1 h1 h2 h1 h2 = 0 := by
  rw [proj1_eq_neg_h2_cross, cross2_diag, Int.mul_zero, Int.neg_zero]

theorem proj_self_zero_2 (h1 h2 : Int) : proj2 h1 h2 h1 h2 = 0 := by
  rw [proj2_eq_h1_cross, cross2_diag, Int.mul_zero]

theorem proj_scale_edge_zero_1 (k h1 h2 : Int) : proj1 (k * h1) (k * h2) h1 h2 = 0 := by
  rw [proj1_eq_neg_h2_cross, cross2_scale_right, cross2_diag, Int.mul_zero, Int.mul_zero, Int.neg_zero]

theorem proj_scale_edge_zero_2 (k h1 h2 : Int) : proj2 (k * h1) (k * h2) h1 h2 = 0 := by
  rw [proj2_eq_h1_cross, cross2_scale_right, cross2_diag, Int.mul_zero, Int.mul_zero]

theorem proj_zero_edge_1 (d1 d2 : Int) : proj1 d1 d2 0 0 = 0 := by
  unfold proj1 dot2
  rw [Int.mul_zero (d1 * 0 + d2 * 0), Int.mul_zero 0, Int.add_zero, Int.zero_mul, Int.sub_self]

theorem proj_zero_edge_2 (d1 d2 : Int) : proj2 d1 d2 0 0 = 0 := by
  unfold proj2 dot2
  rw [Int.mul_zero (d1 * 0 + d2 * 0), Int.mul_zero 0, Int.add_zero, Int.zero_mul, Int.sub_self]

theorem proj1_zero_vec (h1 h2 : Int) : proj1 0 0 h1 h2 = 0 := by
  unfold proj1 dot2
  rw [Int.mul_zero, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.zero_mul, Int.sub_self]

theorem proj2_zero_vec (h1 h2 : Int) : proj2 0 0 h1 h2 = 0 := by
  unfold proj2 dot2
  rw [Int.mul_zero, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.zero_mul, Int.sub_self]

theorem proj_obtuse_of_opposite_cross {d1 d2 e1 e2 h1 h2 : Int}
    (hh : 0 < dot2 h1 h2 h1 h2) (hd : 0 < cross2 h1 h2 d1 d2) (he : cross2 h1 h2 e1 e2 < 0) :
    dot2 (proj1 d1 d2 h1 h2) (proj2 d1 d2 h1 h2) (proj1 e1 e2 h1 h2) (proj2 e1 e2 h1 h2) < 0 := by
  rw [proj_inner_eq_norm_cross]
  exact Int.mul_neg_of_pos_of_neg hh (Int.mul_neg_of_pos_of_neg hd he)

theorem cross2_perp_edge_nonneg (h1 h2 : Int) : 0 <= cross2 h1 h2 (-h2) h1 := by
  unfold cross2
  rw [Int.mul_neg, Int.sub_eq_add_neg, Int.neg_neg]
  have sq1 : 0 <= h1 * h1 := by
    rcases Int.le_total 0 h1 with a | a
    · exact Int.mul_nonneg a a
    · have := Int.mul_nonneg (Int.neg_nonneg.mpr a) (Int.neg_nonneg.mpr a)
      rw [Int.neg_mul_neg] at this; exact this
  have sq2 : 0 <= h2 * h2 := by
    rcases Int.le_total 0 h2 with b | b
    · exact Int.mul_nonneg b b
    · have := Int.mul_nonneg (Int.neg_nonneg.mpr b) (Int.neg_nonneg.mpr b)
      rw [Int.neg_mul_neg] at this; exact this
  exact Int.add_nonneg sq1 sq2

end TetrahedronDihedralHeight
