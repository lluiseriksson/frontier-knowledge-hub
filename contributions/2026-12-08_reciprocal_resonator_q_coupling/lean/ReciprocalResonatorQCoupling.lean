/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11663
  Kincaid, Beaton, Hard & Franck — Reciprocal Coupling Design Q-Factor Identities
  (20 theorems, Init-only).
-/

namespace ReciprocalResonatorQCoupling

def qcNum (qu qr : Nat) : Nat := qu * qr

def qcDen (qu qr : Nat) : Nat := qu + qr

def betaCross (qu _qr : Nat) : Nat := qu

theorem qcDen_comm (qu qr : Nat) : qcDen qu qr = qcDen qr qu :=
  Nat.add_comm qu qr

theorem qcNum_comm (qu qr : Nat) : qcNum qu qr = qcNum qr qu :=
  Nat.mul_comm qu qr

theorem qcDen_ge_qu (qu qr : Nat) : qu <= qcDen qu qr :=
  Nat.le_add_right qu qr

theorem qcDen_ge_qr (qu qr : Nat) : qr <= qcDen qu qr :=
  Nat.le_add_left qr qu

theorem qc_cross_identity (qu qr : Nat) :
    qcNum qu qr = qu * qr := rfl

theorem qc_le_qu_cross (qu qr : Nat) :
    qcNum qu qr <= qu * qcDen qu qr := by
  unfold qcNum
  exact Nat.mul_le_mul_left qu (qcDen_ge_qr qu qr)

theorem qc_le_qr_cross (qu qr : Nat) :
    qcNum qu qr <= qr * qcDen qu qr := by
  rw [qcNum_comm qu qr]
  unfold qcNum
  exact Nat.mul_le_mul_left qr (qcDen_ge_qu qu qr)

theorem qc_strict_lt_qu {qu qr : Nat} (hu : 0 < qu) :
    qcNum qu qr < qu * qcDen qu qr := by
  unfold qcNum qcDen
  rw [Nat.mul_add qu qu qr, Nat.add_comm (qu * qu) (qu * qr)]
  have hpos : 0 < qu * qu := Nat.mul_pos hu hu
  have h := Nat.add_lt_add_left hpos (qu * qr)
  rw [Nat.add_zero] at h
  exact h

theorem qc_strict_lt_qr {qu qr : Nat} (hr : 0 < qr) :
    qcNum qu qr < qr * qcDen qu qr := by
  unfold qcNum qcDen
  rw [Nat.mul_add qr qu qr, Nat.add_comm (qr * qu) (qr * qr), Nat.mul_comm qu qr]
  have hpos : 0 < qr * qr := Nat.mul_pos hr hr
  have h := Nat.add_lt_add_left hpos (qr * qu)
  rw [Nat.add_zero, Nat.add_comm (qr * qu) (qr * qr)] at h
  exact h

theorem critical_coupling_sum_double (q : Nat) : qcDen q q = 2 * q := by
  unfold qcDen
  exact (Nat.two_mul q).symm

theorem critical_coupling_half_cross (q : Nat) :
    2 * qcNum q q = q * qcDen q q := by
  rw [critical_coupling_sum_double]
  unfold qcNum
  rw [Nat.mul_comm q (2 * q), Nat.mul_assoc 2 q q]

theorem beta_identity_cross (qu qr : Nat) :
    qu * qcDen qu qr - qcNum qu qr = qu * qu := by
  unfold qcNum qcDen
  rw [Nat.mul_add qu qu qr, Nat.add_sub_cancel (qu * qu) (qu * qr)]

theorem reciprocal_sum_cross (qu qr : Nat) :
    qr + qu = qcDen qu qr := Nat.add_comm qr qu

theorem qcNum_mono_qu {q1 q2 qr : Nat} (h : q1 <= q2) :
    qcNum q1 qr <= qcNum q2 qr :=
  Nat.mul_le_mul_right qr h

theorem qcNum_mono_qr {qu r1 r2 : Nat} (h : r1 <= r2) :
    qcNum qu r1 <= qcNum qu r2 :=
  Nat.mul_le_mul_left qu h

theorem qcDen_mono_qu {q1 q2 qr : Nat} (h : q1 <= q2) :
    qcDen q1 qr <= qcDen q2 qr :=
  Nat.add_le_add_right h qr

theorem overcoupled_cross {qu qr : Nat} (h : qr < qu) :
    qr * 1 < betaCross qu qr := by
  unfold betaCross
  rw [Nat.mul_one]
  exact h

theorem undercoupled_cross {qu qr : Nat} (h : qu < qr) :
    betaCross qu qr < qr := h

theorem qcNum_sample : qcNum 1200 400 = 480000 := rfl

theorem qcDen_sample : qcDen 1200 400 = 1600 := rfl

end ReciprocalResonatorQCoupling
