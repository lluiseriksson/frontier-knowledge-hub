/-
  HeavyDibaryonColorModel (arXiv:2612.10358)
  Zero-dependency Init-only constructive formalization of constituent-quark
  center-of-mass kinetic subtraction T >= T_cm, color-singlet Casimir pairing
  sums, Yukawa cutoff positivity, and quadratic confinement monotonicity.
-/

namespace HeavyDibaryonColorModel

def cmResidualScaled2 (m1 m2 p1 p2 : Int) : Int :=
  (m1 + m2) * (m2 * (p1 * p1) + m1 * (p2 * p2)) - (m1 * m2) * ((p1 + p2) * (p1 + p2))

theorem sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have hnx : 0 <= -x := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hnx hnx

theorem kinetic_cm_lagrange_identity (m1 m2 p1 p2 : Int) :
    cmResidualScaled2 m1 m2 p1 p2 = (m2 * p1 - m1 * p2) * (m2 * p1 - m1 * p2) := by
  dsimp [cmResidualScaled2]
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  have hr : (m2 * p1 - m1 * p2) * (m2 * p1 - m1 * p2) =
      (m2 * m2 * (p1 * p1) + m1 * m1 * (p2 * p2)) - 2 * (m1 * m2 * (p1 * p2)) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h1 : (m2 * p1) * (m2 * p1) = m2 * m2 * (p1 * p1) := by
      rw [Int.mul_assoc, Int.mul_left_comm p1 m2 p1, ← Int.mul_assoc]
    have h2 : (m1 * p2) * (m1 * p2) = m1 * m1 * (p2 * p2) := by
      rw [Int.mul_assoc, Int.mul_left_comm p2 m1 p2, ← Int.mul_assoc]
    have h3 : (m2 * p1) * (m1 * p2) = m1 * m2 * (p1 * p2) := by
      rw [Int.mul_assoc m2 p1 (m1 * p2), Int.mul_left_comm p1 m1 p2,
          ← Int.mul_assoc m2 m1 (p1 * p2), Int.mul_comm m2 m1]
    have h4 : (m1 * p2) * (m2 * p1) = m1 * m2 * (p1 * p2) := by
      rw [Int.mul_comm (m1 * p2) (m2 * p1), h3]
    rw [h1, h2, h3, h4]
    have hs : ∀ (x y z : Int), (x - z) - (z - y) = (x + y) - 2 * z := by
      intro x y z
      have p1s : x - z = x + -z := Int.sub_eq_add_neg
      have p2s : z - y = z + -y := Int.sub_eq_add_neg
      have p3s : (x - z) - (z - y) = (x - z) + -(z - y) := Int.sub_eq_add_neg
      have p4s : (x + y) - 2 * z = (x + y) + -(2 * z) := Int.sub_eq_add_neg
      rw [p3s, p1s, p2s, Int.neg_add, Int.neg_neg, p4s, Int.two_mul, Int.neg_add]
      rw [Int.add_comm (-z) y, ← Int.add_assoc (x + -z) y (-z),
          Int.add_assoc x (-z) y, Int.add_comm (-z) y, ← Int.add_assoc x y (-z),
          Int.add_assoc (x + y) (-z) (-z)]
    exact hs _ _ _
  have hl_cm : (m1 * m2) * ((p1 + p2) * (p1 + p2)) =
      (m1 * m2 * (p1 * p1) + m1 * m2 * (p2 * p2)) + 2 * (m1 * m2 * (p1 * p2)) := by
    have hp : (p1 + p2) * (p1 + p2) = (p1 * p1 + p2 * p2) + 2 * (p1 * p2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm p2 p1, Int.two_mul (p1 * p2),
          Int.add_assoc (p1 * p1) (p1 * p2) (p1 * p2 + p2 * p2),
          ← Int.add_assoc (p1 * p2) (p1 * p2) (p2 * p2),
          Int.add_comm (p1 * p2 + p1 * p2) (p2 * p2),
          ← Int.add_assoc (p1 * p1) (p2 * p2) (p1 * p2 + p1 * p2)]
    rw [hp, Int.mul_add (m1 * m2), Int.mul_add (m1 * m2), Int.mul_left_comm (m1 * m2) 2 (p1 * p2)]
  have ha1 : m1 * (m2 * (p1 * p1)) = m1 * m2 * (p1 * p1) := (Int.mul_assoc m1 m2 (p1 * p1)).symm
  have ha2 : m1 * (m1 * (p2 * p2)) = m1 * m1 * (p2 * p2) := (Int.mul_assoc m1 m1 (p2 * p2)).symm
  have ha3 : m2 * (m2 * (p1 * p1)) = m2 * m2 * (p1 * p1) := (Int.mul_assoc m2 m2 (p1 * p1)).symm
  have ha4 : m2 * (m1 * (p2 * p2)) = m1 * m2 * (p2 * p2) := by
    rw [← Int.mul_assoc m2 m1 (p2 * p2), Int.mul_comm m2 m1]
  rw [ha1, ha2, ha3, ha4, hl_cm, hr]
  have comb : (m1 * m2 * (p1 * p1) + m1 * m1 * (p2 * p2)) +
      (m2 * m2 * (p1 * p1) + m1 * m2 * (p2 * p2)) =
      (m1 * m2 * (p1 * p1) + m1 * m2 * (p2 * p2)) +
      (m2 * m2 * (p1 * p1) + m1 * m1 * (p2 * p2)) := by
    have swap4 : ∀ (A B C D : Int), (A + D) + (C + B) = (A + B) + (C + D) := by
      intro A B C D
      rw [Int.add_comm C B, Int.add_assoc A D (B + C), ← Int.add_assoc D B C,
          Int.add_comm D B, Int.add_assoc B D C, ← Int.add_assoc A B (D + C),
          Int.add_comm D C]
    exact swap4 _ _ _ _
  rw [comb]
  have sc : ∀ (u v w : Int), (u + v) - (u + w) = v - w := by
    intro u v w
    have s1 : (u + v) - (u + w) = (u + v) + -(u + w) := Int.sub_eq_add_neg
    have s2 : v - w = v + -w := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add, Int.add_assoc u v (-u + -w), Int.add_comm (-u) (-w),
        Int.add_comm v (-w + -u), Int.add_assoc (-w) (-u) v, Int.add_comm (-w) (-u + v),
        ← Int.add_assoc u (-u + v) (-w), ← Int.add_assoc u (-u) v,
        Int.add_right_neg, Int.zero_add, Int.add_comm v (-w)]
  exact sc _ _ _

theorem kinetic_cm_residual_nonneg (m1 m2 p1 p2 : Int) :
    0 <= cmResidualScaled2 m1 m2 p1 p2 := by
  rw [kinetic_cm_lagrange_identity]
  exact sq_nonneg (m2 * p1 - m1 * p2)

theorem kinetic_cm_zero_when_equal_velocity (m1 m2 v : Int) :
    cmResidualScaled2 m1 m2 (m1 * v) (m2 * v) = 0 := by
  rw [kinetic_cm_lagrange_identity]
  have hz : m2 * (m1 * v) - m1 * (m2 * v) = 0 := by
    rw [← Int.mul_assoc m2 m1 v, ← Int.mul_assoc m1 m2 v, Int.mul_comm m2 m1, Int.sub_self]
  rw [hz, Int.mul_zero]

theorem yukawa_cutoff_denom_pos (lam m : Int) (hm : 0 <= m) (hlt : m < lam) :
    0 < lam * lam - m * m := by
  have h1 : 0 < lam - m := Int.sub_pos.mpr hlt
  have hlam : 0 < lam := Int.lt_of_le_of_lt hm hlt
  have h2 : 0 < lam + m := Int.add_pos_of_pos_of_nonneg hlam hm
  have hd : (lam - m) * (lam + m) = lam * lam - m * m := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm m lam]
    have s1 : (lam * lam + lam * m) - (lam * m + m * m) = lam * lam - m * m := by
      have p1 : (lam * lam + lam * m) - (lam * m + m * m) = (lam * lam + lam * m) + -(lam * m + m * m) := Int.sub_eq_add_neg
      have p2 : lam * lam - m * m = lam * lam + -(m * m) := Int.sub_eq_add_neg
      rw [p1, p2, Int.neg_add, Int.add_assoc (lam * lam) (lam * m) (-(lam * m) + -(m * m)),
          ← Int.add_assoc (lam * m) (-(lam * m)) (-(m * m)), Int.add_right_neg, Int.zero_add]
    exact s1
  rw [← hd]
  exact Int.mul_pos h1 h2

theorem yukawa_cutoff_ge_num (lam m : Int) (hm : 0 <= m) (hlt : m < lam) :
    lam * lam - m * m <= lam * lam := by
  have hs : 0 <= m * m := sq_nonneg m
  have _ := hm
  have _ := hlt
  have hle : lam * lam - m * m <= lam * lam - 0 := Int.sub_le_sub_left hs (lam * lam)
  rw [Int.sub_zero] at hle
  exact hle

theorem confinement_potential_nonneg (ac rSq v0 : Int)
    (ha : 0 <= ac) (hr : 0 <= rSq) (hv : 0 <= v0) :
    0 <= 8 * ac * (rSq + v0) :=
  Int.mul_nonneg (Int.mul_nonneg (by decide) ha) (Int.add_nonneg hr hv)

theorem confinement_monotone_in_rSq (ac r1 r2 v0 : Int)
    (ha : 0 <= ac) (hr : r1 <= r2) :
    8 * ac * (r1 + v0) <= 8 * ac * (r2 + v0) :=
  Int.mul_le_mul_of_nonneg_left (Int.add_le_add_right hr v0) (Int.mul_nonneg (by decide) ha)

theorem singlet_casimir_3_eq : (-3 : Int) * 16 / 2 = -24 := by decide

theorem singlet_casimir_6_eq : (-6 : Int) * 16 / 2 = -48 := by decide

theorem dibaryon_casimir_double : (-48 : Int) = 2 * (-24) := by decide

theorem mass_sum_positive (m1 m2 : Int) (h1 : 0 < m1) (h2 : 0 < m2) :
    0 < m1 + m2 := Int.add_pos h1 h2

theorem momentum_conservation_zero_cm (p1 p2 : Int) (h : p1 + p2 = 0) :
    (p1 + p2) * (p1 + p2) = 0 := by
  rw [h, Int.mul_zero]

theorem symmetric_pair_equal_mass_residual (m p1 p2 : Int) :
    cmResidualScaled2 m m p1 p2 = m * m * ((p1 - p2) * (p1 - p2)) := by
  rw [kinetic_cm_lagrange_identity, ← Int.mul_sub]
  rw [Int.mul_assoc m (p1 - p2) (m * (p1 - p2)), Int.mul_left_comm (p1 - p2) m (p1 - p2),
      ← Int.mul_assoc m m ((p1 - p2) * (p1 - p2))]

theorem binding_energy_threshold (eTotal eThresh : Int) (h : eTotal < eThresh) :
    eTotal - eThresh < 0 := by
  have ha := Int.add_lt_add_right h (-eThresh)
  rw [Int.add_right_neg, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem unbound_threshold_gap (eTotal eThresh : Int) (h : eThresh <= eTotal) :
    0 <= eTotal - eThresh :=
  Int.sub_nonneg.mpr h

theorem mass_term_sum_monotone (m1 m2 k1 k2 : Int) (hm : m1 <= m2) (hk : k1 <= k2) :
    m1 + k1 <= m2 + k2 := Int.add_le_add hm hk

theorem harmonic_pair_kinetic_symm (m1 m2 p1 p2 : Int) :
    cmResidualScaled2 m1 m2 p1 p2 = cmResidualScaled2 m2 m1 p2 p1 := by
  rw [kinetic_cm_lagrange_identity, kinetic_cm_lagrange_identity]
  have hn : -(m2 * p1 - m1 * p2) = m1 * p2 - m2 * p1 := Int.neg_sub (m2 * p1) (m1 * p2)
  rw [← hn, Int.neg_mul_neg]

theorem concrete_kinetic_residual_case :
    cmResidualScaled2 1 2 2 3 = (2 * 2 - 1 * 3) * (2 * 2 - 1 * 3) :=
  kinetic_cm_lagrange_identity 1 2 2 3

theorem dibaryon_pair_count_total :
    (6 : Int) * 5 / 2 = 15 := by
  decide

end HeavyDibaryonColorModel
