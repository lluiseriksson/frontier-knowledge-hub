/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11043
  Li et al. — FAST HI Residual Gas Fraction Error-Propagation Variance Laws
  (20 theorems, Init-only).
-/

namespace ResidualFluxErrorProp

def resVarNum (fHal fTot sigTot sigHal : Int) : Int :=
  (fHal * sigTot) * (fHal * sigTot) + (fTot * sigHal) * (fTot * sigHal)

def resFracNum (fHal fTot : Int) : Int := fTot - fHal

theorem flux_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem resVarNum_nonneg (fHal fTot sigTot sigHal : Int) :
    0 <= resVarNum fHal fTot sigTot sigHal :=
  Int.add_nonneg (flux_sq_nonneg _) (flux_sq_nonneg _)

theorem resVarNum_ge_hal_floor (fHal fTot sigTot sigHal : Int) :
    (fTot * sigHal) * (fTot * sigHal) <= resVarNum fHal fTot sigTot sigHal := by
  unfold resVarNum
  have h := Int.add_le_add_right (flux_sq_nonneg (fHal * sigTot)) ((fTot * sigHal) * (fTot * sigHal))
  rw [Int.zero_add] at h
  exact h

theorem resVarNum_ge_tot_floor (fHal fTot sigTot sigHal : Int) :
    (fHal * sigTot) * (fHal * sigTot) <= resVarNum fHal fTot sigTot sigHal := by
  unfold resVarNum
  have h := Int.add_le_add_left (flux_sq_nonneg (fTot * sigHal)) ((fHal * sigTot) * (fHal * sigTot))
  rw [Int.add_zero] at h
  exact h

theorem resVarNum_zero_hal (fTot sigTot sigHal : Int) :
    resVarNum 0 fTot sigTot sigHal = (fTot * sigHal) * (fTot * sigHal) := by
  unfold resVarNum
  rw [Int.zero_mul, Int.mul_zero, Int.zero_add]

theorem resVarNum_zero_sigs (fHal fTot : Int) : resVarNum fHal fTot 0 0 = 0 := by
  unfold resVarNum
  rw [Int.mul_zero fHal, Int.mul_zero fTot, Int.mul_zero 0, Int.add_zero]

theorem resVarNum_even_sigs (fHal fTot sigTot sigHal : Int) :
    resVarNum fHal fTot (-sigTot) (-sigHal) = resVarNum fHal fTot sigTot sigHal := by
  unfold resVarNum
  rw [Int.mul_neg fHal sigTot, Int.neg_mul_neg, Int.mul_neg fTot sigHal, Int.neg_mul_neg]

theorem resVarNum_even_flux (fHal fTot sigTot sigHal : Int) :
    resVarNum (-fHal) (-fTot) sigTot sigHal = resVarNum fHal fTot sigTot sigHal := by
  unfold resVarNum
  rw [Int.neg_mul fHal sigTot, Int.neg_mul_neg, Int.neg_mul fTot sigHal, Int.neg_mul_neg]

theorem resVarNum_scale_sigs (c fHal fTot sigTot sigHal : Int) :
    resVarNum fHal fTot (c * sigTot) (c * sigHal) = c * c * resVarNum fHal fTot sigTot sigHal := by
  unfold resVarNum
  have hk : forall a b : Int, (a * (c * b)) * (a * (c * b)) = c * c * ((a * b) * (a * b)) := by
    intro a b
    have h1 : a * (c * b) = c * (a * b) := by
      rw [<- Int.mul_assoc a c b, Int.mul_comm a c, Int.mul_assoc c a b]
    rw [h1, Int.mul_assoc c (a * b) (c * (a * b)), Int.mul_comm (a * b) (c * (a * b))]
    rw [Int.mul_assoc c (a * b) (a * b), <- Int.mul_assoc c c ((a * b) * (a * b))]
  rw [hk fHal sigTot, hk fTot sigHal, <- Int.mul_add (c * c) _ _]

theorem resVarNum_scale_flux (c fHal fTot sigTot sigHal : Int) :
    resVarNum (c * fHal) (c * fTot) sigTot sigHal = c * c * resVarNum fHal fTot sigTot sigHal := by
  unfold resVarNum
  have hk : forall a b : Int, ((c * a) * b) * ((c * a) * b) = c * c * ((a * b) * (a * b)) := by
    intro a b
    rw [Int.mul_assoc c a b, Int.mul_assoc c (a * b) (c * (a * b)), Int.mul_comm (a * b) (c * (a * b))]
    rw [Int.mul_assoc c (a * b) (a * b), <- Int.mul_assoc c c ((a * b) * (a * b))]
  rw [hk fHal sigTot, hk fTot sigHal, <- Int.mul_add (c * c) _ _]

theorem resVarNum_mono_sigTot {fHal fTot s1 s2 sigHal : Int}
    (hf : 0 <= fHal) (hs : 0 <= s1) (hle : s1 <= s2) :
    resVarNum fHal fTot s1 sigHal <= resVarNum fHal fTot s2 sigHal := by
  unfold resVarNum
  have h1 : 0 <= fHal * s1 := Int.mul_nonneg hf hs
  have hs2 : 0 <= s2 := Int.le_trans hs hle
  have hm : fHal * s1 <= fHal * s2 := Int.mul_le_mul_of_nonneg_left hle hf
  have h2 : 0 <= fHal * s2 := Int.mul_nonneg hf hs2
  exact Int.add_le_add_right (Int.mul_le_mul hm hm h1 h2) _

theorem resVarNum_mono_sigHal {fHal fTot sigTot s1 s2 : Int}
    (hf : 0 <= fTot) (hs : 0 <= s1) (hle : s1 <= s2) :
    resVarNum fHal fTot sigTot s1 <= resVarNum fHal fTot sigTot s2 := by
  unfold resVarNum
  have h1 : 0 <= fTot * s1 := Int.mul_nonneg hf hs
  have hs2 : 0 <= s2 := Int.le_trans hs hle
  have hm : fTot * s1 <= fTot * s2 := Int.mul_le_mul_of_nonneg_left hle hf
  have h2 : 0 <= fTot * s2 := Int.mul_nonneg hf hs2
  exact Int.add_le_add_left (Int.mul_le_mul hm hm h1 h2) _

theorem resVarNum_mono_fHal {f1 f2 fTot sigTot sigHal : Int}
    (hf : 0 <= f1) (hle : f1 <= f2) (hs : 0 <= sigTot) :
    resVarNum f1 fTot sigTot sigHal <= resVarNum f2 fTot sigTot sigHal := by
  unfold resVarNum
  have h1 : 0 <= f1 * sigTot := Int.mul_nonneg hf hs
  have hf2 : 0 <= f2 := Int.le_trans hf hle
  have hm : f1 * sigTot <= f2 * sigTot := Int.mul_le_mul_of_nonneg_right hle hs
  have h2 : 0 <= f2 * sigTot := Int.mul_nonneg hf2 hs
  exact Int.add_le_add_right (Int.mul_le_mul hm hm h1 h2) _

theorem resFracNum_nonneg {fHal fTot : Int} (h : fHal <= fTot) : 0 <= resFracNum fHal fTot :=
  Int.sub_nonneg_of_le h

theorem resFracNum_le_tot {fHal fTot : Int} (h : 0 <= fHal) : resFracNum fHal fTot <= fTot := by
  unfold resFracNum
  have t := Int.sub_le_sub_left h fTot
  rw [Int.sub_zero] at t
  exact t

theorem resFracNum_zero_hal (fTot : Int) : resFracNum 0 fTot = fTot := by
  unfold resFracNum
  exact Int.sub_zero fTot

theorem resFracNum_eq_tot (fTot : Int) : resFracNum fTot fTot = 0 := by
  unfold resFracNum
  exact Int.sub_self fTot

theorem resFracNum_scale (c fHal fTot : Int) : resFracNum (c * fHal) (c * fTot) = c * resFracNum fHal fTot := by
  unfold resFracNum
  exact (Int.mul_sub c fTot fHal).symm

theorem resVarNum_equal_flux_symm (f sigTot sigHal : Int) :
    resVarNum f f sigTot sigHal = resVarNum f f sigHal sigTot := by
  unfold resVarNum
  exact Int.add_comm ((f * sigTot) * (f * sigTot)) ((f * sigHal) * (f * sigHal))

theorem resVarNum_mono_sigs_sum {fHal fTot s1 s2 h1 h2 : Int}
    (hf1 : 0 <= fHal) (hf2 : 0 <= fTot)
    (hs0 : 0 <= s1) (hs : s1 <= s2) (hh0 : 0 <= h1) (hh : h1 <= h2) :
    resVarNum fHal fTot s1 h1 <= resVarNum fHal fTot s2 h2 :=
  Int.le_trans (resVarNum_mono_sigTot hf1 hs0 hs) (resVarNum_mono_sigHal hf2 hh0 hh)

end ResidualFluxErrorProp
