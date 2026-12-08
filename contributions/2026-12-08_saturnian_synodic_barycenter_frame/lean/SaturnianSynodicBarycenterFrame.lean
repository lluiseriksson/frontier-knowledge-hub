/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11278
  Pozzi, Pontani, Beolchi, Susanto & Fantino — CR3BP Synodic Barycenter Frame
  (20 theorems, Init-only).
-/

namespace SaturnianSynodicBarycenterFrame

def r1Scaled (m2 d : Int) : Int := m2 * d

def r2Scaled (m1 d : Int) : Int := -(m1 * d)

def baryMoment (m1 m2 d : Int) : Int := m1 * r1Scaled m2 d + m2 * r2Scaled m1 d

def sepScaled (m1 m2 d : Int) : Int := r1Scaled m2 d - r2Scaled m1 d

def inertiaScaled (m1 m2 d : Int) : Int :=
  m1 * (r1Scaled m2 d * r1Scaled m2 d) + m2 * (r2Scaled m1 d * r2Scaled m1 d)

theorem baryMoment_zero (m1 m2 d : Int) : baryMoment m1 m2 d = 0 := by
  unfold baryMoment r1Scaled r2Scaled
  rw [Int.mul_neg m2 (m1 * d), <- Int.mul_assoc m1 m2 d, <- Int.mul_assoc m2 m1 d]
  rw [Int.mul_comm m2 m1, Int.add_right_neg]

theorem sepScaled_exact (m1 m2 d : Int) : sepScaled m1 m2 d = (m1 + m2) * d := by
  unfold sepScaled r1Scaled r2Scaled
  rw [@Int.sub_eq_add_neg (m2 * d) (-(m1 * d)), Int.neg_neg (m1 * d), Int.add_comm (m2 * d) (m1 * d), <- Int.add_mul m1 m2 d]

theorem inertiaScaled_exact (m1 m2 d : Int) :
    inertiaScaled m1 m2 d = m1 * m2 * (m1 + m2) * (d * d) := by
  unfold inertiaScaled r1Scaled r2Scaled
  rw [Int.neg_mul_neg (m1 * d) (m1 * d)]
  have h1 : m1 * (m2 * d * (m2 * d)) = m1 * m2 * m2 * (d * d) := by
    rw [Int.mul_assoc m2 d (m2 * d), <- Int.mul_assoc d m2 d, Int.mul_comm d m2]
    rw [Int.mul_assoc m2 d d, <- Int.mul_assoc m2 m2 (d * d), <- Int.mul_assoc m1 (m2 * m2) (d * d)]
    rw [<- Int.mul_assoc m1 m2 m2]
  have h2 : m2 * (m1 * d * (m1 * d)) = m1 * m2 * m1 * (d * d) := by
    rw [Int.mul_assoc m1 d (m1 * d), <- Int.mul_assoc d m1 d, Int.mul_comm d m1]
    rw [Int.mul_assoc m1 d d, <- Int.mul_assoc m1 m1 (d * d), <- Int.mul_assoc m2 (m1 * m1) (d * d)]
    rw [<- Int.mul_assoc m2 m1 m1, Int.mul_comm m2 m1]
  rw [h1, h2, <- Int.add_mul (m1 * m2 * m2) (m1 * m2 * m1) (d * d)]
  rw [<- Int.mul_add (m1 * m2) m2 m1, Int.add_comm m2 m1]

theorem r1Scaled_nonneg {m2 d : Int} (hm : 0 <= m2) (hd : 0 <= d) : 0 <= r1Scaled m2 d :=
  Int.mul_nonneg hm hd

theorem r2Scaled_nonpos {m1 d : Int} (hm : 0 <= m1) (hd : 0 <= d) : r2Scaled m1 d <= 0 :=
  Int.neg_nonpos_of_nonneg (Int.mul_nonneg hm hd)

theorem r2_le_r1 {m1 m2 d : Int} (hm1 : 0 <= m1) (hm2 : 0 <= m2) (hd : 0 <= d) :
    r2Scaled m1 d <= r1Scaled m2 d :=
  Int.le_trans (r2Scaled_nonpos hm1 hd) (r1Scaled_nonneg hm2 hd)

theorem sepScaled_nonneg {m1 m2 d : Int} (hm1 : 0 <= m1) (hm2 : 0 <= m2) (hd : 0 <= d) :
    0 <= sepScaled m1 m2 d := by
  rw [sepScaled_exact]
  exact Int.mul_nonneg (Int.add_nonneg hm1 hm2) hd

theorem r1Scaled_le_sep {m1 m2 d : Int} (hm1 : 0 <= m1) (hd : 0 <= d) :
    r1Scaled m2 d <= sepScaled m1 m2 d := by
  rw [sepScaled_exact, Int.add_mul m1 m2 d]
  exact Int.le_add_of_nonneg_left (Int.mul_nonneg hm1 hd)

theorem sepScaled_symm_masses (m1 m2 d : Int) : sepScaled m1 m2 d = sepScaled m2 m1 d := by
  rw [sepScaled_exact, sepScaled_exact, Int.add_comm m1 m2]

theorem sepScaled_equal_masses (m d : Int) : sepScaled m m d = 2 * (m * d) := by
  rw [sepScaled_exact, <- Int.two_mul m, Int.mul_assoc 2 m d]

theorem r1_plus_r2_equal_masses (m d : Int) : r1Scaled m d + r2Scaled m d = 0 :=
  Int.add_right_neg (m * d)

theorem inertiaScaled_symm_masses (m1 m2 d : Int) :
    inertiaScaled m1 m2 d = inertiaScaled m2 m1 d := by
  rw [inertiaScaled_exact, inertiaScaled_exact, Int.mul_comm m1 m2, Int.add_comm m1 m2]

theorem inertiaScaled_nonneg {m1 m2 : Int} (hm1 : 0 <= m1) (hm2 : 0 <= m2) (d : Int) :
    0 <= inertiaScaled m1 m2 d := by
  rw [inertiaScaled_exact]
  have hdd : 0 <= d * d := by
    match Int.le_total 0 d with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      rw [<- Int.neg_mul_neg d d]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hm1 hm2) (Int.add_nonneg hm1 hm2)) hdd

theorem inertiaScaled_zero_sep (m1 m2 : Int) : inertiaScaled m1 m2 0 = 0 := by
  rw [inertiaScaled_exact, Int.mul_zero 0, Int.mul_zero]

theorem r1Scaled_zero_mass (d : Int) : r1Scaled 0 d = 0 := Int.zero_mul d

theorem r2Scaled_zero_mass (d : Int) : r2Scaled 0 d = 0 := by
  unfold r2Scaled
  rw [Int.zero_mul, Int.neg_zero]

theorem sepScaled_mono_d {m1 m2 d1 d2 : Int} (hm1 : 0 <= m1) (hm2 : 0 <= m2) (hd : d1 <= d2) :
    sepScaled m1 m2 d1 <= sepScaled m1 m2 d2 := by
  rw [sepScaled_exact, sepScaled_exact]
  exact Int.mul_le_mul_of_nonneg_left hd (Int.add_nonneg hm1 hm2)

theorem r1Scaled_sample : r1Scaled 2 10 = 20 := rfl

theorem r2Scaled_sample : r2Scaled 3 10 = -30 := rfl

theorem inertiaScaled_sample : inertiaScaled 3 2 10 = 3000 := rfl

end SaturnianSynodicBarycenterFrame
