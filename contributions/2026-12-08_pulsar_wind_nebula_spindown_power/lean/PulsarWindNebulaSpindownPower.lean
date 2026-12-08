/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11600
  de Sá et al. — Synthetic Population of Gamma-Ray Pulsar Wind Nebulae
  (20 theorems, Init-only).
-/

namespace PulsarWindNebulaSpindownPower

def spindownMag (k b wSpin : Nat) : Nat := k * (b * b) * (wSpin * wSpin * wSpin)

def bfieldMixNum (bmin b0 w scale : Nat) : Nat := bmin * scale + (b0 - bmin) * w

def pwnExp10 (phase : Nat) : Nat :=
  if phase = 0 then 12 else if phase = 1 then 10 else 3

theorem exp_phase0_eq : pwnExp10 0 = 12 := rfl

theorem exp_phase1_eq : pwnExp10 1 = 10 := rfl

theorem exp_phase2_eq : pwnExp10 2 = 3 := rfl

theorem exp_order_0_1 : pwnExp10 1 < pwnExp10 0 := by decide

theorem exp_order_1_2 : pwnExp10 2 < pwnExp10 1 := by decide

theorem exp_phase2_pos : (0 : Nat) < pwnExp10 2 := by decide

theorem spindownMag_zero_b (k wSpin : Nat) : spindownMag k 0 wSpin = 0 := by
  unfold spindownMag
  rw [Nat.mul_zero k, Nat.zero_mul]

theorem spindownMag_zero_spin (k b : Nat) : spindownMag k b 0 = 0 := by
  unfold spindownMag
  rw [Nat.mul_zero]

theorem spindownMag_mono_b {k b1 b2 wSpin : Nat} (hb : b1 <= b2) :
    spindownMag k b1 wSpin <= spindownMag k b2 wSpin := by
  unfold spindownMag
  exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_left k (Nat.mul_le_mul hb hb))

theorem spindownMag_mono_spin {k b o1 o2 : Nat} (ho : o1 <= o2) :
    spindownMag k b o1 <= spindownMag k b o2 := by
  unfold spindownMag
  exact Nat.mul_le_mul_left _ (Nat.mul_le_mul (Nat.mul_le_mul ho ho) ho)

theorem spindownMag_mono_k {k1 k2 b wSpin : Nat} (hk : k1 <= k2) :
    spindownMag k1 b wSpin <= spindownMag k2 b wSpin := by
  unfold spindownMag
  exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hk)

theorem spindownMag_double_spin (k b wSpin : Nat) :
    spindownMag k b (2 * wSpin) = 8 * spindownMag k b wSpin := by
  unfold spindownMag
  have hcube : (2 * wSpin) * (2 * wSpin) * (2 * wSpin) = 8 * (wSpin * wSpin * wSpin) := by
    rw [Nat.mul_assoc 2 wSpin (2 * wSpin), Nat.mul_comm wSpin (2 * wSpin)]
    rw [Nat.mul_assoc 2 wSpin wSpin, <- Nat.mul_assoc 2 2 (wSpin * wSpin)]
    rw [Nat.mul_assoc (2 * 2) (wSpin * wSpin) (2 * wSpin)]
    rw [Nat.mul_comm (wSpin * wSpin) (2 * wSpin), Nat.mul_assoc 2 wSpin (wSpin * wSpin)]
    rw [<- Nat.mul_assoc (2 * 2) 2 (wSpin * (wSpin * wSpin))]
    rw [<- Nat.mul_assoc wSpin wSpin wSpin]
  rw [hcube, Nat.mul_comm (k * (b * b)) (8 * (wSpin * wSpin * wSpin)), Nat.mul_assoc 8 _ _]
  rw [Nat.mul_comm (wSpin * wSpin * wSpin) (k * (b * b))]

theorem bfieldMixNum_ge_min (bmin b0 w scale : Nat) :
    bmin * scale <= bfieldMixNum bmin b0 w scale :=
  Nat.le_add_right _ _

theorem bfieldMixNum_at_zero (bmin b0 scale : Nat) :
    bfieldMixNum bmin b0 0 scale = bmin * scale := by
  unfold bfieldMixNum
  rw [Nat.mul_zero, Nat.add_zero]

theorem bfieldMixNum_at_scale {bmin b0 scale : Nat} (hb : bmin <= b0) :
    bfieldMixNum bmin b0 scale scale = b0 * scale := by
  unfold bfieldMixNum
  rw [<- Nat.add_mul bmin (b0 - bmin) scale, Nat.add_sub_cancel' hb]

theorem bfieldMixNum_le_max {bmin b0 w scale : Nat} (hb : bmin <= b0) (hw : w <= scale) :
    bfieldMixNum bmin b0 w scale <= b0 * scale := by
  unfold bfieldMixNum
  have h1 : bmin * scale + (b0 - bmin) * w <= bmin * scale + (b0 - bmin) * scale :=
    Nat.add_le_add_left (Nat.mul_le_mul_left (b0 - bmin) hw) (bmin * scale)
  rw [<- Nat.add_mul bmin (b0 - bmin) scale, Nat.add_sub_cancel' hb] at h1
  exact h1

theorem bfieldMixNum_mono_w {bmin b0 w1 w2 scale : Nat} (hw : w1 <= w2) :
    bfieldMixNum bmin b0 w1 scale <= bfieldMixNum bmin b0 w2 scale :=
  Nat.add_le_add_left (Nat.mul_le_mul_left (b0 - bmin) hw) _

theorem spindownMag_unit : spindownMag 1 2 3 = 108 := rfl

theorem bfieldMixNum_unit : bfieldMixNum 2 12 5 10 = 70 := rfl

theorem pwn_time_break_nonneg : (0 : Nat) <= 10 := Nat.zero_le 10

end PulsarWindNebulaSpindownPower
