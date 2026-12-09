/-
  arXiv:2612.10933 — Token-Level OPSD Paired Gain Decomposition & Taylor Remainder Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace OpsdTokenGainRemainder

def pairedGain (rOn rOff : Int) : Int := rOn - rOff

def stepGain (rOn rTheta : Int) : Int := rOn - rTheta

def linGain (g dOn dOff : Int) : Int := g * (dOn - dOff)

def remBound2 (lR dOn dOff : Int) : Int := lR * (dOn * dOn + dOff * dOff)

theorem opsd_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem stepGain_decompose (rOn rOff rTheta : Int) :
    stepGain rOn rTheta = pairedGain rOn rOff + stepGain rOff rTheta := by
  unfold stepGain pairedGain
  rw [@Int.sub_eq_add_neg rOn rTheta, @Int.sub_eq_add_neg rOn rOff, @Int.sub_eq_add_neg rOff rTheta]
  rw [Int.add_assoc rOn (-rOff) (rOff + -rTheta), <- Int.add_assoc (-rOff) rOff (-rTheta)]
  rw [Int.add_left_neg, Int.zero_add]

theorem pairedGain_zero_eq (r : Int) : pairedGain r r = 0 := Int.sub_self r

theorem pairedGain_antisymm (rOn rOff : Int) : pairedGain rOff rOn = -pairedGain rOn rOff := by
  unfold pairedGain
  rw [@Int.sub_eq_add_neg rOff rOn, @Int.sub_eq_add_neg rOn rOff, @Int.neg_add rOn (-rOff), Int.neg_neg]
  rw [Int.add_comm (-rOn) rOff]

theorem pairedGain_shift (rOn rOff c : Int) :
    pairedGain (rOn + c) (rOff + c) = pairedGain rOn rOff := by
  unfold pairedGain
  rw [@Int.sub_eq_add_neg (rOn + c) (rOff + c), @Int.neg_add rOff c]
  rw [Int.add_assoc rOn c (-rOff + -c), Int.add_comm c (-rOff + -c)]
  rw [Int.add_assoc (-rOff) (-c) c, Int.add_left_neg, Int.add_zero]
  rw [<- @Int.sub_eq_add_neg rOn rOff]

theorem pairedGain_nonneg {rOn rOff : Int} (h : rOff <= rOn) : 0 <= pairedGain rOn rOff :=
  Int.sub_nonneg_of_le h

theorem linGain_zero_grad (dOn dOff : Int) : linGain 0 dOn dOff = 0 := by
  unfold linGain
  rw [Int.zero_mul]

theorem linGain_equal_step (g d : Int) : linGain g d d = 0 := by
  unfold linGain
  rw [Int.sub_self, Int.mul_zero]

theorem linGain_scale_grad (k g dOn dOff : Int) :
    linGain (k * g) dOn dOff = k * linGain g dOn dOff := by
  unfold linGain
  rw [Int.mul_assoc k g (dOn - dOff)]

theorem linGain_scale_step (g k dOn dOff : Int) :
    linGain g (k * dOn) (k * dOff) = k * linGain g dOn dOff := by
  unfold linGain
  rw [<- Int.mul_sub k dOn dOff, <- Int.mul_assoc g k (dOn - dOff), Int.mul_comm g k, Int.mul_assoc k g (dOn - dOff)]

theorem linGain_antisymm_step (g dOn dOff : Int) : linGain g dOff dOn = -linGain g dOn dOff := by
  unfold linGain
  have hd : dOff - dOn = -(dOn - dOff) := by
    rw [@Int.sub_eq_add_neg dOff dOn, @Int.sub_eq_add_neg dOn dOff, @Int.neg_add dOn (-dOff), Int.neg_neg]
    rw [Int.add_comm (-dOn) dOff]
  rw [hd, Int.mul_neg]

theorem remBound2_nonneg {lR : Int} (hl : 0 <= lR) (dOn dOff : Int) :
    0 <= remBound2 lR dOn dOff :=
  Int.mul_nonneg hl (Int.add_nonneg (opsd_sq_nonneg dOn) (opsd_sq_nonneg dOff))

theorem remBound2_zero_L (dOn dOff : Int) : remBound2 0 dOn dOff = 0 := by
  unfold remBound2
  rw [Int.zero_mul]

theorem remBound2_zero_steps (lR : Int) : remBound2 lR 0 0 = 0 := by
  unfold remBound2
  rw [Int.mul_zero, Int.add_zero, Int.mul_zero]

theorem remBound2_symm (lR dOn dOff : Int) : remBound2 lR dOff dOn = remBound2 lR dOn dOff := by
  unfold remBound2
  rw [Int.add_comm (dOff * dOff) (dOn * dOn)]

theorem remBound2_even (lR dOn dOff : Int) : remBound2 lR (-dOn) (-dOff) = remBound2 lR dOn dOff := by
  unfold remBound2
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem remBound2_mono_L {l1 l2 : Int} (hl : l1 <= l2) (dOn dOff : Int) :
    remBound2 l1 dOn dOff <= remBound2 l2 dOn dOff :=
  Int.mul_le_mul_of_nonneg_right hl (Int.add_nonneg (opsd_sq_nonneg dOn) (opsd_sq_nonneg dOff))

theorem remBound2_ge_first {lR : Int} (hl : 0 <= lR) (dOn dOff : Int) :
    lR * (dOn * dOn) <= remBound2 lR dOn dOff := by
  unfold remBound2
  have h := Int.add_le_add_left (opsd_sq_nonneg dOff) (dOn * dOn)
  rw [Int.add_zero] at h
  exact Int.mul_le_mul_of_nonneg_left h hl

theorem remBound2_ge_cross {lR : Int} (hl : 0 <= lR) (dOn dOff : Int) :
    lR * (2 * (dOn * dOff)) <= remBound2 lR dOn dOff := by
  unfold remBound2
  have hsq := opsd_sq_nonneg (dOn - dOff)
  have hex : (dOn - dOff) * (dOn - dOff) = dOn * dOn + dOff * dOff - 2 * (dOn * dOff) := by
    rw [Int.sub_mul dOn dOff (dOn - dOff), Int.mul_sub dOn dOn dOff, Int.mul_sub dOff dOn dOff]
    rw [Int.mul_comm dOff dOn]
    rw [@Int.sub_eq_add_neg (dOn * dOn) (dOn * dOff), @Int.sub_eq_add_neg (dOn * dOff) (dOff * dOff)]
    rw [@Int.sub_eq_add_neg (dOn * dOn + -(dOn * dOff)) (dOn * dOff + -(dOff * dOff))]
    rw [@Int.neg_add (dOn * dOff) (-(dOff * dOff)), Int.neg_neg]
    rw [Int.add_assoc (dOn * dOn) (-(dOn * dOff)) (-(dOn * dOff) + dOff * dOff)]
    rw [<- Int.add_assoc (-(dOn * dOff)) (-(dOn * dOff)) (dOff * dOff), Int.add_comm (-(dOn * dOff) + -(dOn * dOff)) (dOff * dOff)]
    rw [<- Int.add_assoc (dOn * dOn) (dOff * dOff) (-(dOn * dOff) + -(dOn * dOff))]
    rw [<- @Int.neg_add (dOn * dOff) (dOn * dOff), <- Int.two_mul (dOn * dOff)]
    rw [<- @Int.sub_eq_add_neg (dOn * dOn + dOff * dOff) (2 * (dOn * dOff))]
  rw [hex] at hsq
  exact Int.mul_le_mul_of_nonneg_left (Int.le_of_sub_nonneg hsq) hl

theorem remBound2_scale_steps (lR k dOn dOff : Int) :
    remBound2 lR (k * dOn) (k * dOff) = k * k * remBound2 lR dOn dOff := by
  unfold remBound2
  have hf : forall x : Int, (k * x) * (k * x) = (k * k) * (x * x) := by
    intro x
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
  rw [hf dOn, hf dOff, <- Int.mul_add (k * k) (dOn * dOn) (dOff * dOff)]
  rw [<- Int.mul_assoc lR (k * k) (dOn * dOn + dOff * dOff), Int.mul_comm lR (k * k)]
  rw [Int.mul_assoc (k * k) lR (dOn * dOn + dOff * dOff)]

end OpsdTokenGainRemainder
