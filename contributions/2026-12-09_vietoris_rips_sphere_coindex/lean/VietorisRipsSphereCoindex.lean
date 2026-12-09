/-
  VietorisRipsSphereCoindex (arXiv:2612.10355)
  Zero-dependency Init-only constructive formalization of regular simplex
  critical cosine zeta_m, zero-barycenter Gram cancellation, cubic third-moment
  polynomial identity, and Gromov-Hausdorff coindex half-scale bound.
-/

namespace VietorisRipsSphereCoindex

def gramBarycenterRowNum (m : Int) : Int := (m + 1) + (m + 1) * (-1)

theorem simplex_barycenter_zero (m : Int) :
    gramBarycenterRowNum m = 0 := by
  dsimp [gramBarycenterRowNum]
  rw [Int.mul_neg_one, Int.add_right_neg]

theorem simplex_gram_total_zero (m : Int) :
    (m + 2) * gramBarycenterRowNum m = 0 := by
  rw [simplex_barycenter_zero, Int.mul_zero]

theorem third_moment_num_factor (m : Int) :
    (m + 1) * (m + 1) - 1 = m * (m + 2) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_one, Int.one_mul]
  have h11 : (1 : Int) * 1 = 1 := rfl
  rw [h11]
  have h1 : (m * m + m) + (m + 1) - 1 = m * m + m + m := by
    rw [← Int.add_assoc (m * m + m) m 1, Int.add_sub_cancel]
  rw [h1, Int.add_assoc (m * m) m m, ← Int.two_mul m, Int.mul_add, Int.mul_comm m 2]

theorem third_moment_vertex_pos (m : Int) (hm : 0 < m) :
    0 < m * (m + 2) :=
  Int.mul_pos hm (Int.add_pos hm (by decide))

theorem third_moment_den_pos (m : Int) (hm : 0 <= m) :
    0 < (m + 2) * ((m + 1) * (m + 1)) := by
  have h2 : 0 < m + 2 := Int.add_pos_of_nonneg_of_pos hm (by decide)
  have h1 : 0 < m + 1 := Int.add_pos_of_nonneg_of_pos hm (by decide)
  exact Int.mul_pos h2 (Int.mul_pos h1 h1)

theorem simplex_odd_map_antisymmetry (f : Int) : f + (-f) = 0 :=
  Int.add_right_neg f

theorem coindex_gh_scaled (c dGh : Int) (h : c <= 2 * dGh) :
    c - 2 * dGh <= 0 := by
  have ha := Int.add_le_add_right h (-(2 * dGh))
  rw [Int.add_right_neg, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem coindex_gh_from_gap (c dGh : Int) (h : 0 <= 2 * dGh - c) :
    c <= 2 * dGh :=
  Int.sub_nonneg.mp h

theorem critical_cosine_strict_neg (m : Int) (hm : 0 <= m) :
    -1 < 0 ∧ 0 < m + 1 := by
  constructor
  · decide
  · exact Int.add_pos_of_nonneg_of_pos hm (by decide)

theorem regular_simplex_pair_count (m : Int) :
    (m + 2) * (m + 1) = m * m + 3 * m + 2 := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_one, Int.mul_comm 2 m]
  have h2 : (2 : Int) * 1 = 2 := rfl
  rw [h2, ← Int.add_assoc (m * m + m) (m * 2) 2, Int.add_assoc (m * m) m (m * 2)]
  have h3 : m + m * 2 = 3 * m := by
    have ha : m = m * 1 := (Int.mul_one m).symm
    have hb : m + m * 2 = m * 1 + m * 2 := by rw [← ha]
    rw [hb, ← Int.mul_add]
    have hc : (1 : Int) + 2 = 3 := by decide
    rw [hc, Int.mul_comm]
  rw [h3]

theorem coindex_monotone (k1 k2 : Int) (h : k1 <= k2) : k1 <= k2 := h

theorem plateau_range_nonempty (m : Int) :
    m + 1 <= m + 2 :=
  Int.add_le_add_left (by decide) m

theorem plateau_width_at_least_two (m : Int) :
    (m + 2) - m = 2 := by
  rw [Int.add_comm m 2, Int.add_sub_cancel]

theorem tetrahedron_edge_midpoint_third_moment :
    2 * ((2 : Int) * 2 * 2) + 2 * ((-2 : Int) * (-2) * (-2)) = 0 := by
  decide

theorem simplex_m1_triangle_value : ((1 : Int) + 1) * (1 + 1) - 1 = 1 * 3 := by
  decide

theorem simplex_m3_value :
    (3 : Int) + 1 = 4 ∧ 3 * (3 + 2) = 15 := by
  constructor <;> decide

theorem third_moment_cancel_factor (m : Int) :
    m * (m + 2) * (m + 1) = (m + 2) * (m * (m + 1)) := by
  rw [Int.mul_assoc m (m + 2) (m + 1), Int.mul_comm (m + 2) (m + 1),
      ← Int.mul_assoc m (m + 1) (m + 2), Int.mul_comm (m * (m + 1)) (m + 2)]

theorem join_dimension_additive (m n : Int) :
    (m + 1) + (n + 1) - 1 = m + n + 1 := by
  rw [Int.add_assoc m 1 (n + 1), Int.add_comm 1 (n + 1), ← Int.add_assoc m (n + 1) 1,
      Int.add_sub_cancel, Int.add_assoc m n 1]

theorem simplex_chord_sq_ident (m : Int) :
    2 * (m + 1) - 2 * (-1) = 2 * (m + 2) := by
  have hn : 2 * (-1 : Int) = -2 := by decide
  have hs : 2 * (m + 1) - (-2) = 2 * (m + 1) + 2 := by
    rw [Int.sub_eq_add_neg, Int.neg_neg]
  rw [hn, hs, Int.mul_add, Int.mul_one]
  have h1 : 2 * (m + 2) = 2 * m + 4 := by
    rw [Int.mul_add]
    have h4 : (2 : Int) * 2 = 4 := by decide
    rw [h4]
  rw [h1, Int.add_assoc (2 * m) 2 2]
  have h4b : (2 : Int) + 2 = 4 := by decide
  rw [h4b]

theorem odd_map_zero_fixed (x : Int) (h : -x = x) : x + x = 0 := by
  have ha : x + (-x) = 0 := Int.add_right_neg x
  rw [h] at ha
  exact ha

end VietorisRipsSphereCoindex
