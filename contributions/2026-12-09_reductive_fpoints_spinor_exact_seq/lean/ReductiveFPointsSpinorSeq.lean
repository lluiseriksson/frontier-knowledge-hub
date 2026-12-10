-- ReductiveFPointsSpinorSeq.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09970

namespace ReductiveFPointsSpinorSeq

def quatNorm (a b c d : Int) : Int := a * a + b * b + c * c + d * d

def det2 (a b c d : Int) : Int := a * d - b * c

def gaussNorm (a b : Int) : Int := a * a + b * b

def fiberIndexSize (kerCard subCard : Int) : Int := kerCard * subCard

theorem gaussNorm_brahmagupta_mul (a1 b1 a2 b2 : Int) :
    gaussNorm (a1 * a2 - b1 * b2) (a1 * b2 + b1 * a2) =
      gaussNorm a1 b1 * gaussNorm a2 b2 := by
  dsimp [gaussNorm]
  have hx : (a1 * a2 - b1 * b2) * (a1 * a2 - b1 * b2) =
      (a1 * a2) * (a1 * a2) + (b1 * b2) * (b1 * b2) + -(2 * a1 * b1 * a2 * b2) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have h2 : 2 * a1 * b1 * a2 * b2 = a1 * a2 * (b1 * b2) + b1 * b2 * (a1 * a2) := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.add_mul, Int.add_mul]
      ac_rfl
    rw [h2, Int.neg_add]
    ac_rfl
  have hy : (a1 * b2 + b1 * a2) * (a1 * b2 + b1 * a2) =
      (a1 * b2) * (a1 * b2) + (b1 * a2) * (b1 * a2) + 2 * a1 * b1 * a2 * b2 := by
    simp only [Int.add_mul, Int.mul_add]
    have h2 : 2 * a1 * b1 * a2 * b2 = a1 * b2 * (b1 * a2) + b1 * a2 * (a1 * b2) := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.add_mul, Int.add_mul]
      ac_rfl
    rw [h2]
    ac_rfl
  rw [hx, hy, Int.add_mul, Int.mul_add, Int.mul_add]
  have ha : (a1 * a2) * (a1 * a2) + (b1 * b2) * (b1 * b2) + -(2 * a1 * b1 * a2 * b2) +
      ((a1 * b2) * (a1 * b2) + (b1 * a2) * (b1 * a2) + 2 * a1 * b1 * a2 * b2) =
      ((a1 * a2) * (a1 * a2) + (b1 * a2) * (b1 * a2)) + ((a1 * b2) * (a1 * b2) + (b1 * b2) * (b1 * b2)) +
      (-(2 * a1 * b1 * a2 * b2) + 2 * a1 * b1 * a2 * b2) := by ac_rfl
  rw [ha, Int.add_left_neg, Int.add_zero]
  have hm : ∀ p q r s : Int, (p * r) * (q * s) = (p * q) * (r * s) := fun p q r s => by ac_rfl
  rw [hm a1 a1 a2 a2, hm b1 b1 a2 a2, hm a1 a1 b2 b2, hm b1 b1 b2 b2]
  ac_rfl

theorem det2_mul_hom (a1 b1 c1 d1 a2 b2 c2 d2 : Int) :
    det2 (a1 * a2 + b1 * c2) (a1 * b2 + b1 * d2)
         (c1 * a2 + d1 * c2) (c1 * b2 + d1 * d2) =
      det2 a1 b1 c1 d1 * det2 a2 b2 c2 d2 := by
  dsimp [det2]
  have ha : (a1 * a2 + b1 * c2) * (c1 * b2 + d1 * d2) + -((a1 * b2 + b1 * d2) * (c1 * a2 + d1 * c2)) =
      (a1 * d1 + -(b1 * c1)) * (a2 * d2 + -(b2 * c2)) +
      ((a1 * c1 * a2 * b2 + -(a1 * c1 * a2 * b2)) + (b1 * d1 * c2 * d2 + -(b1 * d1 * c2 * d2))) := by
    simp only [Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have hm1 : a1 * a2 * (c1 * b2) = a1 * c1 * a2 * b2 := by ac_rfl
    have hm2 : a1 * b2 * (c1 * a2) = a1 * c1 * a2 * b2 := by ac_rfl
    have hm3 : b1 * c2 * (d1 * d2) = b1 * d1 * c2 * d2 := by ac_rfl
    have hm4 : b1 * d2 * (d1 * c2) = b1 * d1 * c2 * d2 := by ac_rfl
    have hm5 : a1 * a2 * (d1 * d2) = a1 * d1 * (a2 * d2) := by ac_rfl
    have hm6 : a1 * b2 * (d1 * c2) = a1 * d1 * (b2 * c2) := by ac_rfl
    have hm7 : b1 * d2 * (c1 * a2) = b1 * c1 * (a2 * d2) := by ac_rfl
    have hm8 : b1 * c2 * (c1 * b2) = b1 * c1 * (b2 * c2) := by ac_rfl
    rw [hm1, hm2, hm3, hm4, hm5, hm6, hm7, hm8]
    ac_rfl
  simp only [Int.sub_eq_add_neg]
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem det2_identity : det2 1 0 0 1 = 1 := rfl

theorem det2_conjugate_transpose_inv (a b c d : Int) :
    det2 a c b d = det2 a b c d := by
  dsimp [det2]
  rw [Int.mul_comm c b]

theorem quatNorm_nonneg (a b c d : Int) : 0 <= quatNorm a b c d := by
  dsimp [quatNorm]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (hsq a) (hsq b)) (hsq c)) (hsq d)

theorem det2_anti_row (a b c d : Int) :
    det2 c d a b = -det2 a b c d := by
  dsimp [det2]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.mul_comm c b, Int.mul_comm d a, Int.add_comm]

theorem quatNorm_scalar_eval (z : Int) : quatNorm z 0 0 0 = z * z := by
  dsimp [quatNorm]
  rw [Int.add_zero, Int.add_zero, Int.add_zero]

theorem quatNorm_even (a b c d : Int) : quatNorm (-a) (-b) (-c) (-d) = quatNorm a b c d := by
  dsimp [quatNorm]
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg]

theorem quatNorm_example_euler_pair :
    quatNorm (1 * 2 - 2 * (-1) - (-1) * 3 - 1 * 0)
             (1 * (-1) + 2 * 2 + (-1) * 0 - 1 * 3)
             (1 * 3 - 2 * 0 + (-1) * 2 + 1 * (-1))
             (1 * 0 + 2 * 3 - (-1) * (-1) + 1 * 2) =
      quatNorm 1 2 (-1) 1 * quatNorm 2 (-1) 3 0 := rfl

theorem gaussNorm_nonneg (a b : Int) : 0 <= gaussNorm a b := by
  dsimp [gaussNorm]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (hsq a) (hsq b)

theorem gaussNorm_even (a b : Int) : gaussNorm (-a) (-b) = gaussNorm a b := by
  dsimp [gaussNorm]
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem fiberIndexSize_nonneg (k s : Int) (hk : 0 <= k) (hs : 0 <= s) :
    0 <= fiberIndexSize k s :=
  Int.mul_nonneg hk hs

theorem fiberIndexSize_monotone (k s1 s2 : Int) (hk : 0 <= k) (hs : s1 <= s2) :
    fiberIndexSize k s1 <= fiberIndexSize k s2 :=
  Int.mul_le_mul_of_nonneg_left hs hk

theorem fiberIndexSize_additive (k s1 s2 : Int) :
    fiberIndexSize k (s1 + s2) = fiberIndexSize k s1 + fiberIndexSize k s2 :=
  Int.mul_add k s1 s2

theorem fiberIndexSize_ker_only (k : Int) : fiberIndexSize k 1 = k :=
  Int.mul_one k

theorem exact_seq_index_f7_sl2 : 7 * (7 * 7 - 1) = (336 : Int) := rfl

theorem exact_seq_index_f7_gl2 : 336 * (7 - 1) = (2016 : Int) := rfl

theorem exact_seq_hs_index_2 : 2 * (1008 : Int) = 2016 := rfl

theorem toral_exact_seq_rank_add (r1 r2 : Int) : r1 + r2 = r2 + r1 :=
  Int.add_comm r1 r2

theorem spinor_norm_one_unit : quatNorm 1 0 0 0 = 1 := rfl

end ReductiveFPointsSpinorSeq
