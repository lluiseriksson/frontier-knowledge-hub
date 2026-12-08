/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11430
  Komasi, Izadi & Ahmadi — Federated IoT Communication & Quantization
  (20 theorems, Init-only).
-/

namespace FederatedIotCommQuantizationGap

def denseRound (p b m : Nat) : Nat := 2 * p * b * m

def quantUp (p q : Nat) : Nat := p * q

def roundComm (u d : Nat) : Nat := u + d

theorem denseRound_zero_m (p b : Nat) : denseRound p b 0 = 0 := Nat.mul_zero _

theorem denseRound_zero_p (b m : Nat) : denseRound 0 b m = 0 := by
  unfold denseRound
  rw [Nat.mul_zero, Nat.zero_mul, Nat.zero_mul]

theorem denseRound_add_m (p b m1 m2 : Nat) :
    denseRound p b (m1 + m2) = denseRound p b m1 + denseRound p b m2 :=
  Nat.mul_add (2 * p * b) m1 m2

theorem denseRound_mono_m {p b m1 m2 : Nat} (h : m1 <= m2) :
    denseRound p b m1 <= denseRound p b m2 :=
  Nat.mul_le_mul_left (2 * p * b) h

theorem denseRound_mono_b {p b1 b2 m : Nat} (h : b1 <= b2) :
    denseRound p b1 m <= denseRound p b2 m :=
  Nat.mul_le_mul_right m (Nat.mul_le_mul_left (2 * p) h)

theorem denseRound_pos {p b m : Nat} (hp : 0 < p) (hb : 0 < b) (hm : 0 < m) :
    0 < denseRound p b m :=
  Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) hp) hb) hm

theorem denseRound_eq_pairs (p b : Nat) :
    denseRound p b 1 = roundComm (quantUp p b) (quantUp p b) := by
  unfold denseRound quantUp roundComm
  rw [Nat.mul_one, <- Nat.two_mul (p * b), Nat.mul_assoc 2 p b]

theorem quantUp_strict_saving {p q b : Nat} (hp : 0 < p) (hq : q < b) :
    quantUp p q < quantUp p b :=
  Nat.mul_lt_mul_of_pos_left hq hp

theorem quantUp_le_full {p q b : Nat} (hq : q <= b) :
    quantUp p q <= quantUp p b :=
  Nat.mul_le_mul_left p hq

theorem quantUp_saving_exact (p q b : Nat) :
    quantUp p b - quantUp p q = p * (b - q) :=
  (Nat.mul_sub p b q).symm

theorem quantUp_mono_p {p1 p2 q : Nat} (h : p1 <= p2) :
    quantUp p1 q <= quantUp p2 q :=
  Nat.mul_le_mul_right q h

theorem quantUp_zero_q (p : Nat) : quantUp p 0 = 0 := Nat.mul_zero p

theorem roundComm_comm (u d : Nat) : roundComm u d = roundComm d u := Nat.add_comm u d

theorem roundComm_symm_eq (u : Nat) : roundComm u u = 2 * u := (Nat.two_mul u).symm

theorem roundComm_mono {u1 u2 d1 d2 : Nat} (hu : u1 <= u2) (hd : d1 <= d2) :
    roundComm u1 d1 <= roundComm u2 d2 := Nat.add_le_add hu hd

theorem roundComm_quant_le {p q b : Nat} (hq : q <= b) :
    roundComm (quantUp p q) (quantUp p q) <= denseRound p b 1 := by
  rw [denseRound_eq_pairs p b]
  exact roundComm_mono (quantUp_le_full hq) (quantUp_le_full hq)

theorem denseRound_unit_m (p b : Nat) : denseRound p b 1 = 2 * p * b := Nat.mul_one _

theorem denseRound_sample : denseRound 10 8 3 = 480 := rfl

theorem quantUp_sample : quantUp 10 4 = 40 := rfl

theorem roundComm_sample : roundComm 40 40 = 80 := rfl

end FederatedIotCommQuantizationGap
