-- TransferRobustFunctionalHuber.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09977

namespace TransferRobustFunctionalHuber

def absInt (t : Int) : Int := if 0 <= t then t else -t

def huberQuad (t : Int) : Int := t * t

def huberLin (t th : Int) : Int := 2 * th * absInt t - th * th

def huberVal (t th : Int) : Int :=
  if absInt t <= th then huberQuad t else huberLin t th

def symDensity2 (fp fm : Int) : Int := fp + fm

def weightedRiskTerm (w r : Int) : Int := w * (r * r)

theorem absInt_even (t : Int) : absInt (-t) = absInt t := by
  dsimp [absInt]
  split <;> split
  · next h1 h2 =>
    have hle : t <= 0 := by
      have hn := Int.neg_le_neg h1
      rw [Int.neg_neg, Int.neg_zero] at hn
      exact hn
    rw [Int.le_antisymm hle h2]
    decide
  · rfl
  · exact Int.neg_neg t
  · next h1 h2 =>
    have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h2)
    rw [Int.zero_sub] at hp
    exact False.elim (h1 (Int.le_of_lt hp))

theorem huber_c0_join_at_theta (th : Int) :
    2 * th * th - th * th = th * th := by
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul, Int.add_mul, Int.add_sub_cancel]

theorem huber_quad_le_diff (t th : Int) :
    huberQuad t - (2 * th * absInt t - th * th) = (absInt t - th) * (absInt t - th) := by
  have hsq : absInt t * absInt t = t * t := by
    dsimp [absInt]
    split
    · rfl
    · exact Int.neg_mul_neg t t
  dsimp [huberQuad]
  rw [← hsq]
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have h2 : 2 * th * absInt t = th * absInt t + th * absInt t := by
    have h21 : (2 : Int) = 1 + 1 := rfl
    rw [h21, Int.add_mul, Int.one_mul, Int.add_mul]
  rw [h2, Int.neg_add]
  have ha : absInt t * absInt t + (-(th * absInt t) + -(th * absInt t) + th * th) =
      absInt t * absInt t + -(absInt t * th) + (-(th * absInt t) + th * th) := by
    rw [Int.mul_comm (absInt t) th]
    ac_rfl
  exact ha

theorem huber_quad_ge_lin (t th : Int) :
    2 * th * absInt t - th * th <= huberQuad t := by
  have hd := huber_quad_le_diff t th
  have hsq : 0 <= (absInt t - th) * (absInt t - th) := by
    have hs : ∀ x : Int, 0 <= x * x := fun x => by
      if hx : 0 <= x then exact Int.mul_nonneg hx hx else
        have hneg : 0 <= -x := by
          simpa [Int.zero_sub] using Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge hx))
        rw [← Int.neg_mul_neg x x]
        exact Int.mul_nonneg hneg hneg
    exact hs (absInt t - th)
  rw [← hd] at hsq
  exact Int.sub_nonneg.mp hsq

theorem huberVal_le_quad (t th : Int) :
    huberVal t th <= huberQuad t := by
  dsimp [huberVal]
  split
  · exact Int.le_refl _
  · exact huber_quad_ge_lin t th

theorem huberVal_even (t th : Int) :
    huberVal (-t) th = huberVal t th := by
  dsimp [huberVal, huberQuad, huberLin]
  rw [absInt_even t, Int.neg_mul_neg t t]

theorem huberVal_zero (th : Int) (hth : 0 <= th) :
    huberVal 0 th = 0 := by
  dsimp [huberVal, absInt, huberQuad]
  simp [hth]

theorem huberLin_zero_branch (th : Int) :
    huberLin 0 th = -(th * th) := by
  dsimp [huberLin, absInt]
  rw [Int.mul_zero, Int.zero_sub]

theorem huberLin_even (t th : Int) :
    huberLin (-t) th = huberLin t th := by
  dsimp [huberLin]
  rw [absInt_even t]

theorem huberVal_nonneg (t th : Int) (hth : 0 <= th) :
    0 <= huberVal t th := by
  dsimp [huberVal]
  split
  · dsimp [huberQuad]
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hneg : 0 <= -t := by
        simpa [Int.zero_sub] using Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge ht))
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg hneg hneg
  · next hnot =>
    dsimp [huberLin]
    have hgt : th < absInt t := Int.lt_of_not_ge hnot
    have hle : th <= absInt t := Int.le_of_lt hgt
    have h2 : 2 * th * absInt t = th * absInt t + th * absInt t := by
      have h21 : (2 : Int) = 1 + 1 := rfl
      rw [h21, Int.add_mul, Int.one_mul, Int.add_mul]
    rw [h2, Int.sub_eq_add_neg, Int.add_assoc]
    have hdiff : 0 <= th * absInt t + -(th * th) := by
      rw [← Int.mul_neg, ← Int.mul_add, ← Int.sub_eq_add_neg]
      exact Int.mul_nonneg hth (Int.sub_nonneg.mpr hle)
    exact Int.add_nonneg (Int.mul_nonneg hth (Int.le_trans hth hle)) hdiff

theorem symDensity2_symmetric (fp fm : Int) :
    symDensity2 fm fp = symDensity2 fp fm :=
  Int.add_comm fm fp

theorem symDensity2_nonneg (fp fm : Int) (hp : 0 <= fp) (hm : 0 <= fm) :
    0 <= symDensity2 fp fm :=
  Int.add_nonneg hp hm

theorem symDensity2_of_even (f : Int) :
    symDensity2 f f = 2 * f := by
  dsimp [symDensity2]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul]

theorem symDensity2_odd_moment_zero (f x : Int) :
    symDensity2 f f * x + symDensity2 f f * (-x) = 0 := by
  rw [Int.mul_neg, Int.add_right_neg]

theorem weightedRiskTerm_nonneg (w r : Int) (hw : 0 <= w) :
    0 <= weightedRiskTerm w r := by
  dsimp [weightedRiskTerm]
  have hsq : 0 <= r * r := by
    if hr : 0 <= r then exact Int.mul_nonneg hr hr else
      have hneg : 0 <= -r := by
        simpa [Int.zero_sub] using Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge hr))
      rw [← Int.neg_mul_neg r r]
      exact Int.mul_nonneg hneg hneg
  exact Int.mul_nonneg hw hsq

theorem weightedRiskTerm_exact_zero (w : Int) :
    weightedRiskTerm w 0 = 0 := by
  dsimp [weightedRiskTerm]
  exact Int.mul_zero w

theorem weightedRiskTerm_additive (w1 w2 r : Int) :
    weightedRiskTerm (w1 + w2) r = weightedRiskTerm w1 r + weightedRiskTerm w2 r :=
  Int.add_mul w1 w2 (r * r)

theorem bayes_risk_mean_shift_nonneg (p b : Int) (hp : 0 <= p) :
    0 <= p * (b * b) :=
  weightedRiskTerm_nonneg p b hp

theorem huber_quad_even (t : Int) : huberQuad (-t) = huberQuad t :=
  Int.neg_mul_neg t t

theorem absInt_of_nonneg (t : Int) (ht : 0 <= t) : absInt t = t := by
  dsimp [absInt]
  split
  · rfl
  · next hn => exact False.elim (hn ht)

end TransferRobustFunctionalHuber
