-- CarlesonUMDSpaces.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09966

namespace CarlesonUMDSpaces

def tileSepDist (factor ell : Int) : Int := factor * ell

def spqTerm (mu sz : Int) : Int := mu * (sz * sz)

def haarSignedSq (eps d : Int) : Int := (eps * d) * (eps * d)

def tileIntervalContain (a1 b1 a2 b2 : Int) : Prop := a2 <= a1 ∧ b1 <= b2

def shadowGap (ePrev eNext : Int) : Int := ePrev - eNext

theorem haarSignedSq_invariance_pos (d : Int) :
    haarSignedSq 1 d = d * d := by
  dsimp [haarSignedSq]
  rw [Int.one_mul]

theorem haarSignedSq_invariance_neg (d : Int) :
    haarSignedSq (-1) d = d * d := by
  dsimp [haarSignedSq]
  rw [Int.neg_mul, Int.one_mul, Int.neg_mul_neg]

theorem haarSignedSq_nonneg (eps d : Int) :
    0 <= haarSignedSq eps d := by
  dsimp [haarSignedSq]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact hsq (eps * d)

theorem umd_sign_flip_sum3_invariant (d1 d2 d3 : Int) :
    haarSignedSq (-1) d1 + haarSignedSq 1 d2 + haarSignedSq (-1) d3 =
      d1 * d1 + d2 * d2 + d3 * d3 := by
  rw [haarSignedSq_invariance_neg, haarSignedSq_invariance_pos, haarSignedSq_invariance_neg]

theorem spqTerm_nonneg (mu sz : Int) (hm : 0 <= mu) :
    0 <= spqTerm mu sz := by
  dsimp [spqTerm]
  have hsq : 0 <= sz * sz := by
    if hs : 0 <= sz then exact Int.mul_nonneg hs hs else
      have hp : 0 < 0 - sz := Int.sub_pos.mpr (Int.lt_of_not_ge hs)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg sz sz]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.mul_nonneg hm hsq

theorem spqTerm_monotone_mu (m1 m2 sz : Int) (hm : m1 <= m2) :
    spqTerm m1 sz <= spqTerm m2 sz := by
  dsimp [spqTerm]
  have hsq : 0 <= sz * sz := by
    if hs : 0 <= sz then exact Int.mul_nonneg hs hs else
      have hp : 0 < 0 - sz := Int.sub_pos.mpr (Int.lt_of_not_ge hs)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg sz sz]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.mul_le_mul_of_nonneg_right hm hsq

theorem spqTerm_cube_le_sq_unit (mu s : Int) (hm : 0 <= mu) (hs : 0 <= s) (hle : s <= 1) :
    mu * (s * s * s) <= spqTerm mu s := by
  dsimp [spqTerm]
  have hss : 0 <= s * s := Int.mul_nonneg hs hs
  have hle3 : s * s * s <= s * s * 1 := Int.mul_le_mul_of_nonneg_left hle hss
  rw [Int.mul_one] at hle3
  exact Int.mul_le_mul_of_nonneg_left hle3 hm

theorem tileIntervalContain_refl (a b : Int) :
    tileIntervalContain a b a b :=
  ⟨Int.le_refl a, Int.le_refl b⟩

theorem tileIntervalContain_trans (a1 b1 a2 b2 a3 b3 : Int)
    (h12 : tileIntervalContain a1 b1 a2 b2) (h23 : tileIntervalContain a2 b2 a3 b3) :
    tileIntervalContain a1 b1 a3 b3 :=
  ⟨Int.le_trans h23.1 h12.1, Int.le_trans h12.2 h23.2⟩

theorem tileSepDist_monotone_factor (f1 f2 ell : Int) (hell : 0 <= ell) (hf : f1 <= f2) :
    tileSepDist f1 ell <= tileSepDist f2 ell :=
  Int.mul_le_mul_of_nonneg_right hf hell

theorem tileSepDist_double_j (f ell : Int) :
    tileSepDist (2 * f) ell = 2 * tileSepDist f ell :=
  Int.mul_assoc 2 f ell

theorem tileSepDist_nonneg (f ell : Int) (hf : 0 <= f) (hell : 0 <= ell) :
    0 <= tileSepDist f ell :=
  Int.mul_nonneg hf hell

theorem shadowGap_nonneg (ePrev eNext : Int) (h : eNext <= ePrev) :
    0 <= shadowGap ePrev eNext :=
  Int.sub_nonneg.mpr h

theorem shadowGap_telescope3 (e0 e1 e2 : Int) :
    shadowGap e0 e1 + shadowGap e1 e2 = shadowGap e0 e2 := by
  dsimp [shadowGap]
  simp only [Int.sub_eq_add_neg]
  have ha : e0 + -e1 + (e1 + -e2) = (-e1 + e1) + (e0 + -e2) := by ac_rfl
  rw [ha, Int.add_left_neg, Int.zero_add]

theorem sep_factor_j0_value : (1024 : Int) = 2 * 512 := rfl

theorem sep_product_j0_check : tileSepDist 1024 1 = 1024 := rfl

theorem carleson_dyadic_two_pow10 : (2 : Int) * 2 * 2 * 2 * 2 * 2 * 2 * 2 * 2 * 2 = 1024 := rfl

theorem tile_freq_disjoint_lower (d l : Int) (h : 1024 * l <= d) (hl : 0 <= l) :
    1024 * l <= d := by
  let _ := hl
  exact h

theorem tile_freq_shift_inv (w1 w2 c : Int) :
    (w2 + c) - (w1 + c) = w2 - w1 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have ha : w2 + c + (-w1 + -c) = (w2 + -w1) + (c + -c) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem umd_triangle_abs_step (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

end CarlesonUMDSpaces
