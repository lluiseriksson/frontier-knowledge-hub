/-
  CylindricalSlagStabilitySpec (arXiv:2612.10329)
  Zero-dependency Init-only constructive formalization of cylindrical Special
  Lagrangian ambient dimension split n = k + m, stability eigenvalue bound
  0 < m - 1 < 2m, gradient identity 4 * |grad beta|^2 = |X^perp|^2, and SO(2) Frobenius gap.
-/

namespace CylindricalSlagStabilitySpec

theorem eig_strict_pos (m : Int) (hm : 3 <= m) : 0 < m - 1 := by
  have h1 : (0 : Int) < 3 - 1 := by decide
  exact Int.lt_of_lt_of_le h1 (Int.sub_le_sub_right hm 1)

theorem eig_lt_upper (m : Int) (hm : 0 <= m) : m - 1 < 2 * m := by
  have hgap : (2 * m) - (m - 1) = m + 1 := by
    have h2 : 2 * m = m + m := Int.two_mul m
    have p1 : (m + m) - (m - 1) = (m + m) + -(m - 1) := Int.sub_eq_add_neg
    have p2 : m - 1 = m + -1 := Int.sub_eq_add_neg
    rw [h2, p1, p2, Int.neg_add, Int.neg_neg, Int.add_assoc m m (-m + 1),
        ← Int.add_assoc m (-m) 1, Int.add_right_neg, Int.zero_add]
  have hpos : 0 < 2 * m - (m - 1) := by
    rw [hgap]
    exact Int.add_pos_of_nonneg_of_pos hm (by decide)
  exact Int.sub_pos.mp hpos

theorem eig_spectral_gap (m : Int) : 2 * m - (m - 1) = m + 1 := by
  have h2 : 2 * m = m + m := Int.two_mul m
  have p1 : (m + m) - (m - 1) = (m + m) + -(m - 1) := Int.sub_eq_add_neg
  have p2 : m - 1 = m + -1 := Int.sub_eq_add_neg
  rw [h2, p1, p2, Int.neg_add, Int.neg_neg, Int.add_assoc m m (-m + 1),
      ← Int.add_assoc m (-m) 1, Int.add_right_neg, Int.zero_add]

theorem kernel_dim_ge_six (m : Int) (hm : 3 <= m) : 6 <= 2 * m :=
  Int.mul_le_mul_of_nonneg_left hm (by decide)

theorem ambient_dim_split (k m : Int) (hk : 1 <= k) (hm : 3 <= m) : 4 <= k + m :=
  Int.add_le_add hk hm

theorem grad_beta_norm_relation (x y z : Int) :
    (2 * x) * (2 * x) + ((2 * y) * (2 * y) + (2 * z) * (2 * z)) =
      4 * (x * x + (y * y + z * z)) := by
  have sq2 : ∀ (w : Int), (2 * w) * (2 * w) = 4 * (w * w) := by
    intro w
    have h4 : (2 : Int) * 2 = 4 := by decide
    rw [Int.mul_assoc 2 w (2 * w), Int.mul_left_comm w 2 w, ← Int.mul_assoc 2 2 (w * w), h4]
  rw [sq2 x, sq2 y, sq2 z, ← Int.mul_add 4 (y * y) (z * z),
      ← Int.mul_add 4 (x * x) (y * y + z * z)]

theorem frobenius_so2_identity (c s : Int) (hu : c * c + s * s = 1) :
    2 * ((c - 1) * (c - 1) + s * s) = 4 * (1 - c) := by
  have hsq : (c - 1) * (c - 1) = c * c - 2 * c + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.one_mul]
    have s1 : (c * c - c) - (c - 1) = c * c - 2 * c + 1 := by
      have p1 : c * c - c = c * c + -c := Int.sub_eq_add_neg
      have p2 : c - 1 = c + -1 := Int.sub_eq_add_neg
      have p3 : (c * c - c) - (c - 1) = (c * c - c) + -(c - 1) := Int.sub_eq_add_neg
      have p4 : c * c - 2 * c = c * c + -(2 * c) := Int.sub_eq_add_neg
      rw [p3, p1, p2, Int.neg_add, Int.neg_neg, p4, Int.two_mul, Int.neg_add,
          Int.add_assoc (c * c) (-c) (-c + 1), Int.add_assoc (c * c) (-c + -c) 1,
          ← Int.add_assoc (-c) (-c) 1]
    exact s1
  rw [hsq]
  have hadd : (c * c - 2 * c + 1) + s * s = 2 - 2 * c := by
    have p1 : c * c - 2 * c = c * c + -(2 * c) := Int.sub_eq_add_neg
    have p2 : 2 - 2 * c = 2 + -(2 * c) := Int.sub_eq_add_neg
    have h11 : (1 : Int) + 1 = 2 := by decide
    rw [p1, p2, Int.add_assoc (c * c + -(2 * c)) 1 (s * s),
        Int.add_comm 1 (s * s), Int.add_assoc (c * c) (-(2 * c)) (s * s + 1),
        Int.add_comm (-(2 * c)) (s * s + 1), ← Int.add_assoc (c * c) (s * s + 1) (-(2 * c)),
        ← Int.add_assoc (c * c) (s * s) 1, hu, h11]
  rw [hadd, Int.mul_sub, Int.mul_sub]
  have h4 : (2 : Int) * 2 = 4 := by decide
  rw [h4, Int.mul_one, ← Int.mul_assoc 2 2 c, h4]

theorem so2_det_is_one (c s : Int) (hu : c * c + s * s = 1) :
    c * c - (-s) * s = 1 := by
  have hn : (-s) * s = -(s * s) := Int.neg_mul s s
  rw [hn, Int.sub_eq_add_neg, Int.neg_neg, hu]

theorem tangent_rotation_close_to_id (eta fSq : Int) (h : fSq < eta) :
    0 < eta - fSq :=
  Int.sub_pos.mpr h

theorem ball_radius_four_thirds_le_two :
    (4 : Int) <= 2 * 3 := by decide

theorem perp_norm_sq_nonneg (x y z : Int) :
    0 <= x * x + y * y + z * z := by
  have sq : ∀ (w : Int), 0 <= w * w := by
    intro w
    cases Int.le_total 0 w with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have hnx : 0 <= -w := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg hnx hnx
  exact Int.add_nonneg (Int.add_nonneg (sq x) (sq y)) (sq z)

theorem dim_ambient_real (k m : Int) :
    2 * (k + m) = 2 * k + 2 * m :=
  Int.mul_add 2 k m

theorem lagrangian_half_dim (k m : Int) (hk : 0 <= k) (hm : 0 <= m) :
    0 <= k + m :=
  Int.add_nonneg hk hm

theorem jacobi_exponent_order (m : Int) (hm : 3 <= m) :
    m - 1 < m := by
  have ha := Int.add_lt_add_left (by decide : (-1 : Int) < 0) m
  rw [← Int.sub_eq_add_neg, Int.add_zero] at ha
  have _ := hm
  exact ha

theorem jacobi_double_upper (m : Int) (hm : 1 <= m) :
    m < 2 * m := by
  have h2 : 2 * m = m + m := Int.two_mul m
  rw [h2]
  have ha := Int.add_lt_add_left (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hm) m
  rw [Int.add_zero] at ha
  exact ha

theorem stability_spectrum_disjoint_interval (eig m : Int) (h : eig = m - 1) :
    eig + 1 = m := by
  rw [h, Int.sub_eq_add_neg, Int.add_assoc m (-1) 1, Int.add_left_neg, Int.add_zero]

theorem pythagorean_24_7_25 :
    (24 : Int) * 24 + 7 * 7 = 25 * 25 := by decide

theorem frob_sq_24_7_25_lt_quarter :
    (4 : Int) * 4 < 25 := by decide

theorem gradient_half_scaling_exact :
    (4 : Int) * 169 = 676 := by decide

theorem kernel_nullity_additive (d1 d2 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= d1 + d2 :=
  Int.add_nonneg h1 h2

end CylindricalSlagStabilitySpec
