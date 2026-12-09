/-
  AerosolPopulationLatent (arXiv:2612.10370)
  Zero-dependency Init-only constructive formalization of particle-resolved
  aerosol number/mass distributions, M_bar identity, and two-population mixing.
-/

namespace AerosolPopulationLatent

def mixNum (w1 w2 z1 z2 : Int) : Int := w1 * z1 + w2 * z2
def mixDen (w1 w2 : Int) : Int := w1 + w2

theorem mix_homogeneous_scale (k w1 w2 z1 z2 : Int) :
    mixNum (k * w1) (k * w2) z1 z2 = k * mixNum w1 w2 z1 z2 := by
  dsimp [mixNum]
  rw [Int.mul_assoc, Int.mul_assoc, ← Int.mul_add]

theorem mix_den_scale (k w1 w2 : Int) :
    mixDen (k * w1) (k * w2) = k * mixDen w1 w2 := by
  dsimp [mixDen]
  rw [← Int.mul_add]

theorem mix_equal_latents (w1 w2 z : Int) :
    mixNum w1 w2 z z = mixDen w1 w2 * z := by
  dsimp [mixNum, mixDen]
  rw [← Int.add_mul]

theorem mix_lower_bound (w1 w2 z1 z2 : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hz : z1 <= z2) :
    mixDen w1 w2 * z1 <= mixNum w1 w2 z1 z2 := by
  dsimp [mixNum, mixDen]
  rw [Int.add_mul]
  have hle : w2 * z1 <= w2 * z2 := Int.mul_le_mul_of_nonneg_left hz hw2
  have _ := hw1
  exact Int.add_le_add_left hle (w1 * z1)

theorem mix_upper_bound (w1 w2 z1 z2 : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hz : z1 <= z2) :
    mixNum w1 w2 z1 z2 <= mixDen w1 w2 * z2 := by
  dsimp [mixNum, mixDen]
  rw [Int.add_mul]
  have hle : w1 * z1 <= w1 * z2 := Int.mul_le_mul_of_nonneg_left hz hw1
  have _ := hw2
  exact Int.add_le_add_right hle (w2 * z2)

theorem mix_comm (w1 w2 z1 z2 : Int) :
    mixNum w1 w2 z1 z2 = mixNum w2 w1 z2 z1 := by
  dsimp [mixNum]
  exact Int.add_comm (w1 * z1) (w2 * z2)

theorem mix_zero_first (w2 z1 z2 : Int) :
    mixNum 0 w2 z1 z2 = w2 * z2 := by
  dsimp [mixNum]
  rw [Int.zero_mul, Int.zero_add]

theorem mix_zero_second (w1 z1 z2 : Int) :
    mixNum w1 0 z1 z2 = w1 * z1 := by
  dsimp [mixNum]
  rw [Int.zero_mul, Int.add_zero]

theorem total_mass_nonneg_2 (n1 n2 m1 m2 : Int)
    (hn1 : 0 <= n1) (hn2 : 0 <= n2) (hm1 : 0 <= m1) (hm2 : 0 <= m2) :
    0 <= n1 * m1 + n2 * m2 :=
  Int.add_nonneg (Int.mul_nonneg hn1 hm1) (Int.mul_nonneg hn2 hm2)

theorem bridge_cross_product (n m nTot _mTot : Int) :
    (n * m) * nTot = m * (n * nTot) := by
  rw [Int.mul_comm n m, Int.mul_assoc]

theorem bridge_identity_num_mass (n m : Int) :
    n * m * n = m * (n * n) := by
  rw [Int.mul_comm n m, Int.mul_assoc]

theorem mean_mass_lower_bound (n1 n2 m1 m2 : Int)
    (hn1 : 0 <= n1) (hn2 : 0 <= n2) (hm : m1 <= m2) :
    (n1 + n2) * m1 <= n1 * m1 + n2 * m2 :=
  mix_lower_bound n1 n2 m1 m2 hn1 hn2 hm

theorem mean_mass_upper_bound (n1 n2 m1 m2 : Int)
    (hn1 : 0 <= n1) (hn2 : 0 <= n2) (hm : m1 <= m2) :
    n1 * m1 + n2 * m2 <= (n1 + n2) * m2 :=
  mix_upper_bound n1 n2 m1 m2 hn1 hn2 hm

theorem count_share_nonneg (n : Int) (hn : 0 <= n) : 0 <= n := hn

theorem part_le_total_2 (n1 n2 : Int) (hn2 : 0 <= n2) :
    n1 <= n1 + n2 := by
  have h := Int.add_le_add_left hn2 n1
  rw [Int.add_zero] at h
  exact h

theorem mass_monotone_in_particle (n m1 m2 : Int) (hn : 0 <= n) (hm : m1 <= m2) :
    n * m1 <= n * m2 :=
  Int.mul_le_mul_of_nonneg_left hm hn

theorem observable_expectation_additive (w1 w2 p1 p2 q1 q2 : Int) :
    (w1 * (p1 + q1) + w2 * (p2 + q2)) = (w1 * p1 + w2 * p2) + (w1 * q1 + w2 * q2) := by
  rw [Int.mul_add, Int.mul_add, Int.add_assoc (w1 * p1) (w1 * q1) (w2 * p2 + w2 * q2),
      Int.add_left_comm (w1 * q1) (w2 * p2) (w2 * q2),
      ← Int.add_assoc (w1 * p1) (w2 * p2) (w1 * q1 + w2 * q2)]

theorem observable_expectation_scale (c w1 w2 p1 p2 : Int) :
    w1 * (c * p1) + w2 * (c * p2) = c * (w1 * p1 + w2 * p2) := by
  rw [Int.mul_left_comm w1 c p1, Int.mul_left_comm w2 c p2, ← Int.mul_add]

theorem mixture_num_conservation (n1 n2 : Int) :
    n1 + n2 = n2 + n1 := Int.add_comm n1 n2

theorem concrete_aerosol_bridge :
    (10 : Int) * (10 + 20 + 10) * 1 = 40 * 10 := by
  decide

end AerosolPopulationLatent
