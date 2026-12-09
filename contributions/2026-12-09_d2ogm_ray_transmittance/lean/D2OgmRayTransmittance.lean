/-
  arXiv:2612.10783 — D2-OGM Dual-Domain Ray Transmittance & Boundary Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace D2OgmRayTransmittance

def hitStep (b x : Int) : Int := b * x
def passStep (s b x : Int) : Int := (s - b) * x
def reluDiff (a b : Int) : Int := if _ : b <= a then a - b else 0

theorem hit_plus_pass_step (s b x : Int) :
    hitStep b x + passStep s b x = s * x := by
  unfold hitStep passStep
  rw [Int.sub_mul, ← Int.add_sub_assoc]
  have h : b * x + s * x = s * x + b * x := Int.add_comm (b * x) (s * x)
  rw [h, Int.add_sub_cancel]

theorem ray_two_step_conservation (s b1 b2 x0 : Int) :
    s * hitStep b1 x0 + hitStep b2 (passStep s b1 x0) + passStep s b2 (passStep s b1 x0) =
      s * s * x0 := by
  rw [Int.add_assoc, hit_plus_pass_step s b2 (passStep s b1 x0)]
  rw [← Int.mul_add, hit_plus_pass_step s b1 x0, Int.mul_assoc]

theorem ray_three_step_conservation (s b1 b2 b3 x0 : Int) :
    s * s * hitStep b1 x0 + s * hitStep b2 (passStep s b1 x0) +
        hitStep b3 (passStep s b2 (passStep s b1 x0)) +
        passStep s b3 (passStep s b2 (passStep s b1 x0)) =
      s * s * s * x0 := by
  rw [Int.add_assoc (s * s * hitStep b1 x0 + s * hitStep b2 (passStep s b1 x0))]
  rw [hit_plus_pass_step s b3 (passStep s b2 (passStep s b1 x0))]
  rw [Int.add_assoc (s * s * hitStep b1 x0), ← Int.mul_add]
  rw [hit_plus_pass_step s b2 (passStep s b1 x0)]
  rw [Int.mul_assoc s s (hitStep b1 x0), ← Int.mul_add]
  rw [← Int.mul_add s (hitStep b1 x0) (passStep s b1 x0)]
  rw [hit_plus_pass_step s b1 x0, Int.mul_assoc, Int.mul_assoc]

theorem hit_step_nonneg {b x : Int} (hb : 0 <= b) (hx : 0 <= x) :
    0 <= hitStep b x := by
  exact Int.mul_nonneg hb hx

theorem pass_step_nonneg {s b x : Int} (hbs : b <= s) (hx : 0 <= x) :
    0 <= passStep s b x := by
  exact Int.mul_nonneg (Int.sub_nonneg.mpr hbs) hx

theorem hit_step_le_total {s b x : Int} (hbs : b <= s) (hx : 0 <= x) :
    hitStep b x <= s * x := by
  exact Int.mul_le_mul_of_nonneg_right hbs hx

theorem pass_step_le_total {s b x : Int} (hb : 0 <= b) (hx : 0 <= x) :
    passStep s b x <= s * x := by
  have h1 : s - b <= s := Int.sub_le_self s hb
  exact Int.mul_le_mul_of_nonneg_right h1 hx

theorem hit_step_zero (x : Int) : hitStep 0 x = 0 := by
  exact Int.zero_mul x

theorem pass_step_zero (s x : Int) : passStep s 0 x = s * x := by
  unfold passStep
  rw [Int.sub_zero]

theorem hit_step_full (s x : Int) : hitStep s x = s * x := rfl

theorem pass_step_full (s x : Int) : passStep s s x = 0 := by
  unfold passStep
  rw [Int.sub_self, Int.zero_mul]

theorem hit_step_zero_prior (b : Int) : hitStep b 0 = 0 := by
  exact Int.mul_zero b

theorem pass_step_zero_prior (s b : Int) : passStep s b 0 = 0 := by
  exact Int.mul_zero (s - b)

theorem hit_step_monotone {b1 b2 x : Int} (h : b1 <= b2) (hx : 0 <= x) :
    hitStep b1 x <= hitStep b2 x := by
  exact Int.mul_le_mul_of_nonneg_right h hx

theorem pass_step_antitone {s b1 b2 x : Int} (h : b1 <= b2) (hx : 0 <= x) :
    passStep s b2 x <= passStep s b1 x := by
  exact Int.mul_le_mul_of_nonneg_right (Int.sub_le_sub_left h s) hx

theorem relu_diff_nonneg (a b : Int) : 0 <= reluDiff a b := by
  unfold reluDiff
  by_cases h : b <= a
  · rw [dite_eq_left h]
    exact Int.sub_nonneg.mpr h
  · rw [dite_eq_right h]
    exact Int.le_refl 0

theorem relu_diff_of_le {a b : Int} (h : a <= b) : reluDiff a b = 0 := by
  unfold reluDiff
  by_cases hba : b <= a
  · rw [dite_eq_left hba]
    have heq : a = b := Int.le_antisymm h hba
    rw [heq, Int.sub_self]
  · rw [dite_eq_right hba]

theorem relu_diff_of_ge {a b : Int} (h : b <= a) : reluDiff a b = a - b := by
  unfold reluDiff
  rw [dite_eq_left h]

theorem relu_diff_le_self {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    reluDiff a b <= a := by
  unfold reluDiff
  by_cases h : b <= a
  · rw [dite_eq_left h]
    exact Int.sub_le_self a hb
  · rw [dite_eq_right h]
    exact ha

theorem relu_diff_self (a : Int) : reluDiff a a = 0 := by
  rw [relu_diff_of_ge (Int.le_refl a), Int.sub_self]

end D2OgmRayTransmittance
