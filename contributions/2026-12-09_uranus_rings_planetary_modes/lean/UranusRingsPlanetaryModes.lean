-- UranusRingsPlanetaryModes.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10011

namespace UranusRingsPlanetaryModes

def n2Num (mu j2 r2 j4 r4 : Int) : Int :=
  mu * (8 + 12 * j2 * r2 - 15 * j4 * r4)

def k2Num (mu j2 r2 j4 r4 : Int) : Int :=
  mu * (8 - 12 * j2 * r2 + 45 * j4 * r4)

def patternNum (m nRes kRes : Int) : Int := m * nRes - kRes

def rmsdSum2 (e1 e2 e3 : Int) : Int := e1 * e1 + e2 * e2 + e3 * e3

theorem epicyclic_splitting_identity (mu j2 r2 j4 r4 : Int) :
    n2Num mu j2 r2 j4 r4 - k2Num mu j2 r2 j4 r4 =
      mu * (24 * j2 * r2 - 60 * j4 * r4) := by
  dsimp [n2Num, k2Num]
  rw [← Int.mul_sub]
  congr 1
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have h12 : 12 * j2 * r2 + 12 * j2 * r2 = 24 * j2 * r2 := by
    rw [← Int.add_mul, ← Int.add_mul]
    have c : (12 : Int) + 12 = 24 := rfl
    rw [c]
  have h60 : -(15 * j4 * r4) + -(45 * j4 * r4) = -(60 * j4 * r4) := by
    rw [← Int.neg_add, ← Int.add_mul, ← Int.add_mul]
    have c : (15 : Int) + 45 = 60 := rfl
    rw [c]
  have ha : 8 + 12 * j2 * r2 + -(15 * j4 * r4) + (-8 + 12 * j2 * r2 + -(45 * j4 * r4)) =
      (8 + -8) + (12 * j2 * r2 + 12 * j2 * r2) + (-(15 * j4 * r4) + -(45 * j4 * r4)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add, h12, h60]

theorem epicyclic_sum_identity (mu j2 r2 j4 r4 : Int) :
    n2Num mu j2 r2 j4 r4 + k2Num mu j2 r2 j4 r4 =
      mu * (16 + 30 * j4 * r4) := by
  dsimp [n2Num, k2Num]
  rw [← Int.mul_add]
  congr 1
  simp only [Int.sub_eq_add_neg]
  have h30 : -(15 * j4 * r4) + 45 * j4 * r4 = 30 * j4 * r4 := by
    have h45 : 45 * j4 * r4 = 15 * j4 * r4 + 30 * j4 * r4 := by
      have c : (45 : Int) = 15 + 30 := rfl
      rw [c, Int.add_mul, Int.add_mul]
    rw [h45, ← Int.add_assoc, Int.add_left_neg, Int.zero_add]
  have ha : 8 + 12 * j2 * r2 + -(15 * j4 * r4) + (8 + -(12 * j2 * r2) + 45 * j4 * r4) =
      (8 + 8) + (12 * j2 * r2 + -(12 * j2 * r2)) + (-(15 * j4 * r4) + 45 * j4 * r4) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero, h30]
  rfl

theorem keplerian_limit_equal (mu : Int) :
    n2Num mu 0 0 0 0 = 8 * mu ∧ k2Num mu 0 0 0 0 = 8 * mu := by
  dsimp [n2Num, k2Num]
  rw [Int.mul_comm mu 8]
  exact ⟨rfl, rfl⟩

theorem splitting_zero_in_keplerian (mu : Int) :
    n2Num mu 0 0 0 0 - k2Num mu 0 0 0 0 = 0 := by
  have h := keplerian_limit_equal mu
  rw [h.1, h.2, Int.sub_self]

theorem n2_gt_k2_of_j2_pos_j4_neg (mu j2 r2 j4 r4 : Int)
    (hmu : 0 < mu) (hsplit : 0 < 24 * j2 * r2 - 60 * j4 * r4) :
    k2Num mu j2 r2 j4 r4 < n2Num mu j2 r2 j4 r4 := by
  have h := epicyclic_splitting_identity mu j2 r2 j4 r4
  have hpos : 0 < n2Num mu j2 r2 j4 r4 - k2Num mu j2 r2 j4 r4 := by
    rw [h]
    exact Int.mul_pos hmu hsplit
  exact Int.sub_pos.mp hpos

theorem patternNum_mode1 (nRes kRes : Int) :
    patternNum 1 nRes kRes = nRes - kRes := by
  dsimp [patternNum]
  rw [Int.one_mul]

theorem patternNum_lindblad_gap (m nRes kRes : Int) :
    m * nRes - patternNum m nRes kRes = kRes := by
  dsimp [patternNum]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : m * nRes + (-(m * nRes) + kRes) = (m * nRes + -(m * nRes)) + kRes := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem patternNum_monotone_m (m1 m2 nRes kRes : Int) (hm : m1 <= m2) (hn : 0 <= nRes) :
    patternNum m1 nRes kRes <= patternNum m2 nRes kRes := by
  dsimp [patternNum]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right hm hn) (-kRes)

theorem patternNum_strict_above_inner (m nRes kRes : Int) (hk : kRes < m * nRes) :
    0 < patternNum m nRes kRes :=
  Int.sub_pos.mpr hk

theorem rmsdSum2_nonneg (e1 e2 e3 : Int) : 0 <= rmsdSum2 e1 e2 e3 := by
  dsimp [rmsdSum2]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge ht))
      have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg hneg hneg
  exact Int.add_nonneg (Int.add_nonneg (hsq e1) (hsq e2)) (hsq e3)

theorem rmsdSum2_zero_exact_fit : rmsdSum2 0 0 0 = 0 := rfl

theorem rmsdSum2_even (e1 e2 e3 : Int) :
    rmsdSum2 (-e1) (-e2) (-e3) = rmsdSum2 e1 e2 e3 := by
  dsimp [rmsdSum2]
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg]

theorem rmsdSum2_scale (s e1 e2 e3 : Int) :
    rmsdSum2 (s * e1) (s * e2) (s * e3) = s * s * rmsdSum2 e1 e2 e3 := by
  dsimp [rmsdSum2]
  have h1 : s * e1 * (s * e1) = s * s * (e1 * e1) := by ac_rfl
  have h2 : s * e2 * (s * e2) = s * s * (e2 * e2) := by ac_rfl
  have h3 : s * e3 * (s * e3) = s * s * (e3 * e3) := by ac_rfl
  rw [h1, h2, h3, ← Int.mul_add, ← Int.mul_add]

theorem eccentric_radial_amplitude_bound (a am : Int) (hle : am <= a) :
    0 <= a - am :=
  Int.sub_nonneg.mpr hle

theorem radial_bounds_bracket (a am : Int) (ham : 0 <= am) :
    a - am <= a + am := by
  have hle : -am <= am := by
    have hnn : 0 <= am + am := Int.add_nonneg ham ham
    have hs := Int.add_le_add_left hnn (-am)
    rw [Int.add_zero, ← Int.add_assoc, Int.add_left_neg, Int.zero_add] at hs
    exact hs
  rw [Int.sub_eq_add_neg]
  exact Int.add_le_add_left hle a

theorem pericenter_le_semimajor (a am : Int) (ham : 0 <= am) :
    a - am <= a := by
  have hneg : -am <= 0 := by
    have hs := Int.add_le_add_left ham (-am)
    rwa [Int.add_zero, Int.add_left_neg] at hs
  rw [Int.sub_eq_add_neg]
  have hs := Int.add_le_add_left hneg a
  rwa [Int.add_zero] at hs

theorem apocenter_ge_semimajor (a am : Int) (ham : 0 <= am) :
    a <= a + am := by
  have hs := Int.add_le_add_left ham a
  rwa [Int.add_zero] at hs

theorem mode_m_ge_two_double_gap (nRes kRes : Int) :
    patternNum 2 nRes kRes - patternNum 1 nRes kRes = nRes := by
  dsimp [patternNum]
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul, Int.one_mul, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : nRes + nRes + -kRes + (-nRes + kRes) = nRes + (nRes + -nRes) + (-kRes + kRes) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]

theorem oblateness_j2_positive_shift (mu j2 r2 : Int) (hmu : 0 < mu) (hj2 : 0 < j2) (hr2 : 0 < r2) :
    0 < 24 * j2 * r2 * mu :=
  Int.mul_pos (Int.mul_pos (Int.mul_pos (by decide) hj2) hr2) hmu

theorem precession_corotation_balance (m nRes : Int) (hm : 0 <= m) (hn : 0 <= nRes) :
    0 <= m * nRes :=
  Int.mul_nonneg hm hn

end UranusRingsPlanetaryModes
