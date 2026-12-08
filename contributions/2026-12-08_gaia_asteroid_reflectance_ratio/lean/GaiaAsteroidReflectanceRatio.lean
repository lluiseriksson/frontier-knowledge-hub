/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11155
  Mahlke et al. — Gaia DR4 Asteroid Reflectance Calibration Bias & Mirror Transmission
  (20 theorems, Init-only).
-/

namespace GaiaAsteroidReflectanceRatio

def obsFluxDiff (rTrue tAst tSa fSa : Int) : Int :=
  rTrue * tAst * fSa - rTrue * tSa * fSa

def redSlope (r1 r2 : Int) : Int := r2 - r1

theorem obsFluxDiff_factored (rTrue tAst tSa fSa : Int) :
    obsFluxDiff rTrue tAst tSa fSa = rTrue * (tAst - tSa) * fSa := by
  unfold obsFluxDiff
  rw [Int.mul_sub rTrue tAst tSa, Int.sub_mul (rTrue * tAst) (rTrue * tSa) fSa]

theorem obsFluxDiff_balanced (rTrue t fSa : Int) : obsFluxDiff rTrue t t fSa = 0 := by
  rw [obsFluxDiff_factored, Int.sub_self, Int.mul_zero, Int.zero_mul]

theorem obsFluxDiff_zero_r (tAst tSa fSa : Int) : obsFluxDiff 0 tAst tSa fSa = 0 := by
  rw [obsFluxDiff_factored, Int.zero_mul, Int.zero_mul]

theorem obsFluxDiff_zero_sa (rTrue tAst tSa : Int) : obsFluxDiff rTrue tAst tSa 0 = 0 := by
  rw [obsFluxDiff_factored, Int.mul_zero]

theorem obsFluxDiff_nonneg_redden {rTrue tAst tSa fSa : Int}
    (hr : 0 <= rTrue) (ht : tSa <= tAst) (hf : 0 <= fSa) :
    0 <= obsFluxDiff rTrue tAst tSa fSa := by
  rw [obsFluxDiff_factored]
  exact Int.mul_nonneg (Int.mul_nonneg hr (Int.sub_nonneg_of_le ht)) hf

theorem obsFluxDiff_nonpos_blue {rTrue tAst tSa fSa : Int}
    (hr : 0 <= rTrue) (ht : tAst <= tSa) (hf : 0 <= fSa) :
    obsFluxDiff rTrue tAst tSa fSa <= 0 := by
  rw [obsFluxDiff_factored]
  have hn : 0 <= -(rTrue * (tAst - tSa) * fSa) := by
    rw [<- Int.mul_neg (rTrue * (tAst - tSa)) fSa]
    rw [Int.mul_assoc rTrue (tAst - tSa) (-fSa), Int.mul_comm (tAst - tSa) (-fSa)]
    rw [<- Int.mul_assoc rTrue (-fSa) (tAst - tSa), Int.mul_neg rTrue fSa, Int.neg_mul (rTrue * fSa) (tAst - tSa)]
    rw [<- Int.mul_neg (rTrue * fSa) (tAst - tSa), @Int.neg_sub tAst tSa]
    exact Int.mul_nonneg (Int.mul_nonneg hr hf) (Int.sub_nonneg_of_le ht)
  have hle := Int.neg_le_neg hn
  rw [Int.neg_zero, Int.neg_neg] at hle
  exact hle

theorem obsFluxDiff_antisym_t (rTrue tAst tSa fSa : Int) :
    obsFluxDiff rTrue tSa tAst fSa = -(obsFluxDiff rTrue tAst tSa fSa) := by
  rw [obsFluxDiff_factored, obsFluxDiff_factored, <- @Int.neg_sub tAst tSa]
  rw [Int.mul_neg rTrue (tAst - tSa), Int.neg_mul (rTrue * (tAst - tSa)) fSa]

theorem obsFluxDiff_mono_tAst {rTrue t1 t2 tSa fSa : Int}
    (hr : 0 <= rTrue) (hf : 0 <= fSa) (ht : t1 <= t2) :
    obsFluxDiff rTrue t1 tSa fSa <= obsFluxDiff rTrue t2 tSa fSa := by
  rw [obsFluxDiff_factored, obsFluxDiff_factored]
  exact Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right ht tSa) hr) hf

theorem obsFluxDiff_scale_r (k rTrue tAst tSa fSa : Int) :
    obsFluxDiff (k * rTrue) tAst tSa fSa = k * obsFluxDiff rTrue tAst tSa fSa := by
  rw [obsFluxDiff_factored, obsFluxDiff_factored, Int.mul_assoc k rTrue (tAst - tSa), Int.mul_assoc k (rTrue * (tAst - tSa)) fSa]

theorem obsFluxDiff_scale_sa (k rTrue tAst tSa fSa : Int) :
    obsFluxDiff rTrue tAst tSa (k * fSa) = k * obsFluxDiff rTrue tAst tSa fSa := by
  rw [obsFluxDiff_factored, obsFluxDiff_factored]
  rw [<- Int.mul_assoc (rTrue * (tAst - tSa)) k fSa, Int.mul_comm (rTrue * (tAst - tSa)) k]
  rw [Int.mul_assoc k (rTrue * (tAst - tSa)) fSa]

theorem redSlope_flat (r : Int) : redSlope r r = 0 := by
  unfold redSlope
  exact Int.sub_self r

theorem redSlope_antisym (r1 r2 : Int) : redSlope r2 r1 = -(redSlope r1 r2) := by
  unfold redSlope
  exact (Int.neg_sub r2 r1).symm

theorem redSlope_shift (r1 r2 c : Int) : redSlope (r1 + c) (r2 + c) = redSlope r1 r2 := by
  unfold redSlope
  exact Int.add_sub_add_right r2 c r1

theorem redSlope_add (r1 r2 r3 : Int) : redSlope r1 r2 + redSlope r2 r3 = redSlope r1 r3 := by
  unfold redSlope
  rw [Int.add_comm (r2 - r1) (r3 - r2)]
  rw [@Int.sub_eq_add_neg r3 r2, @Int.sub_eq_add_neg r2 r1]
  rw [Int.add_assoc r3 (-r2) (r2 + -r1), <- Int.add_assoc (-r2) r2 (-r1), Int.add_left_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg r3 r1]

theorem redSlope_scale (k r1 r2 : Int) : redSlope (k * r1) (k * r2) = k * redSlope r1 r2 := by
  unfold redSlope
  exact (Int.mul_sub k r2 r1).symm

theorem redSlope_nonneg {r1 r2 : Int} (h : r1 <= r2) : 0 <= redSlope r1 r2 :=
  Int.sub_nonneg_of_le h

theorem obsFluxDiff_sample : obsFluxDiff 2 11 10 5 = 10 := rfl

theorem obsFluxDiff_balanced_sample : obsFluxDiff 4 6 6 10 = 0 := rfl

theorem redSlope_sample : redSlope 3 7 = 4 := rfl

theorem redSlope_zero_sample : redSlope 5 5 = 0 := rfl

end GaiaAsteroidReflectanceRatio
