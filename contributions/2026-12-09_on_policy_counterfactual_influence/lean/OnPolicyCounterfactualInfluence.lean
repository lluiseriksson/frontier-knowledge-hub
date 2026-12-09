-- OnPolicyCounterfactualInfluence.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10058

namespace OnPolicyCounterfactualInfluence

def influenceStep (d future : Int) : Int := d + future

def directCredit (eta ip : Int) : Int := -(eta * ip)

def twoStepInfluence (d1 d2 s12 : Int) : Int := d1 + s12 * d2

def threeStepFirst (d1 d2 d3 s12 s13 s23 : Int) : Int :=
  d1 + s12 * twoStepInfluence d2 d3 s23 + s13 * d3

theorem influenceStep_zero_future (d : Int) :
    influenceStep d 0 = d :=
  Int.add_zero d

theorem influenceStep_zero_direct (future : Int) :
    influenceStep 0 future = future :=
  Int.zero_add future

theorem influenceStep_additive (d1 d2 f1 f2 : Int) :
    influenceStep (d1 + d2) (f1 + f2) = influenceStep d1 f1 + influenceStep d2 f2 := by
  dsimp [influenceStep]
  ac_rfl

theorem influenceStep_monotone (d1 d2 f1 f2 : Int) (hd : d1 <= d2) (hf : f1 <= f2) :
    influenceStep d1 f1 <= influenceStep d2 f2 :=
  Int.add_le_add hd hf

theorem influenceStep_ge_direct_of_nonneg (d future : Int) (hf : 0 <= future) :
    d <= influenceStep d future := by
  dsimp [influenceStep]
  have ha := Int.add_le_add_left hf d
  rwa [Int.add_zero] at ha

theorem influenceStep_indirect_residual (d future : Int) :
    influenceStep d future - d = future := by
  dsimp [influenceStep]
  rw [Int.sub_eq_add_neg]
  have ha : d + future + -d = (d + -d) + future := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem directCredit_zero_eta (ip : Int) : directCredit 0 ip = 0 := by
  dsimp [directCredit]
  rw [Int.zero_mul]
  rfl

theorem directCredit_zero_orthogonal (eta : Int) : directCredit eta 0 = 0 := by
  dsimp [directCredit]
  rw [Int.mul_zero]
  rfl

theorem directCredit_scale_eta (c eta ip : Int) :
    directCredit (c * eta) ip = c * directCredit eta ip := by
  dsimp [directCredit]
  rw [Int.mul_assoc, Int.mul_neg]

theorem directCredit_pos_of_aligned_loss (eta ip : Int) (heta : 0 <= eta) (hip : ip <= 0) :
    0 <= directCredit eta ip := by
  dsimp [directCredit]
  have hneg : 0 <= -ip := by simpa [Int.zero_sub] using (Int.sub_nonneg.mpr hip)
  rw [← Int.mul_neg]
  exact Int.mul_nonneg heta hneg

theorem directCredit_additive_ip (eta ip1 ip2 : Int) :
    directCredit eta (ip1 + ip2) = directCredit eta ip1 + directCredit eta ip2 := by
  dsimp [directCredit]
  rw [Int.mul_add, Int.neg_add]

theorem twoStepInfluence_tracin_collapse (d1 d2 : Int) :
    twoStepInfluence d1 d2 0 = d1 := by
  dsimp [twoStepInfluence]
  rw [Int.zero_mul, Int.add_zero]

theorem twoStepInfluence_nonneg (d1 d2 s12 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2) (hs : 0 <= s12) :
    0 <= twoStepInfluence d1 d2 s12 :=
  Int.add_nonneg h1 (Int.mul_nonneg hs h2)

theorem twoStepInfluence_indirect_gap (d1 d2 s12 : Int) :
    twoStepInfluence d1 d2 s12 - d1 = s12 * d2 := by
  dsimp [twoStepInfluence]
  rw [Int.sub_eq_add_neg]
  have ha : d1 + s12 * d2 + -d1 = (d1 + -d1) + s12 * d2 := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem threeStepFirst_collapse (d1 d2 d3 : Int) :
    threeStepFirst d1 d2 d3 0 0 0 = d1 := by
  dsimp [threeStepFirst, twoStepInfluence]
  simp only [Int.zero_mul, Int.add_zero]

theorem threeStepFirst_expanded (d1 d2 d3 s12 s13 s23 : Int) :
    threeStepFirst d1 d2 d3 s12 s13 s23 =
      d1 + s12 * d2 + (s12 * s23 + s13) * d3 := by
  dsimp [threeStepFirst, twoStepInfluence]
  rw [Int.mul_add, Int.add_mul]
  ac_rfl

theorem threeStepFirst_nonneg (d1 d2 d3 s12 s13 s23 : Int)
    (h1 : 0 <= d1) (h2 : 0 <= d2) (h3 : 0 <= d3)
    (hs12 : 0 <= s12) (hs13 : 0 <= s13) (hs23 : 0 <= s23) :
    0 <= threeStepFirst d1 d2 d3 s12 s13 s23 := by
  dsimp [threeStepFirst]
  have h2i := twoStepInfluence_nonneg d2 d3 s23 h2 h3 hs23
  exact Int.add_nonneg (Int.add_nonneg h1 (Int.mul_nonneg hs12 h2i)) (Int.mul_nonneg hs13 h3)

theorem directCredit_total_two_steps (eta ip1 ip2 : Int) :
    directCredit eta ip1 + directCredit eta ip2 = directCredit eta (ip1 + ip2) :=
  (directCredit_additive_ip eta ip1 ip2).symm

theorem credit_conservation_one_step (d : Int) :
    influenceStep d 0 - d = 0 := by
  rw [influenceStep_zero_future, Int.sub_self]

theorem indirect_sign_preservation (s fut : Int) (hs : 0 <= s) (hf : 0 <= fut) :
    0 <= s * fut :=
  Int.mul_nonneg hs hf

end OnPolicyCounterfactualInfluence
