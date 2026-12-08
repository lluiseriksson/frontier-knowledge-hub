/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11196
  Dai et al. — SALT Overload Drain Conservation & TTL Idle Window Charge
  (20 theorems, Init-only).
-/

namespace SaltLlmOverloadDrainBound

def excessRate (lamHi cap : Int) : Int := lamHi - cap

def drainSlack (cap lamLo : Int) : Int := cap - lamLo

def overloadBacklog (lamHi cap lamLo tp tau : Int) : Int :=
  excessRate lamHi cap * tp - drainSlack cap lamLo * tau

def ttlCharge (z h : Int) : Int := if z <= h then z else h

theorem overloadBacklog_zero_drain (lamHi cap lamLo tp : Int) :
    overloadBacklog lamHi cap lamLo tp 0 = excessRate lamHi cap * tp := by
  unfold overloadBacklog
  rw [Int.mul_zero, Int.sub_zero]

theorem overloadBacklog_anti_tau {lamHi cap lamLo tp t1 t2 : Int}
    (hs : 0 <= drainSlack cap lamLo) (ht : t1 <= t2) :
    overloadBacklog lamHi cap lamLo tp t2 <= overloadBacklog lamHi cap lamLo tp t1 := by
  unfold overloadBacklog
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left ht hs) (excessRate lamHi cap * tp)

theorem overloadBacklog_mono_tp {lamHi cap lamLo t1 t2 tau : Int}
    (he : 0 <= excessRate lamHi cap) (ht : t1 <= t2) :
    overloadBacklog lamHi cap lamLo t1 tau <= overloadBacklog lamHi cap lamLo t2 tau := by
  unfold overloadBacklog
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left ht he) (drainSlack cap lamLo * tau)

theorem excessRate_nonneg {lamHi cap : Int} (h : cap <= lamHi) : 0 <= excessRate lamHi cap :=
  Int.sub_nonneg_of_le h

theorem drainSlack_nonneg {cap lamLo : Int} (h : lamLo <= cap) : 0 <= drainSlack cap lamLo :=
  Int.sub_nonneg_of_le h

theorem drainSlack_le_cap {cap lamLo : Int} (h : 0 <= lamLo) : drainSlack cap lamLo <= cap :=
  Int.sub_le_self cap h

theorem drainSlack_pos {cap lamLo : Int} (h : lamLo + 1 <= cap) : 1 <= drainSlack cap lamLo := by
  unfold drainSlack
  have hs := Int.sub_le_sub_right h lamLo
  rw [Int.add_comm lamLo 1, Int.add_sub_cancel] at hs
  exact hs

theorem ttlCharge_le_z (z h : Int) : ttlCharge z h <= z := by
  unfold ttlCharge
  split
  · exact Int.le_refl z
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem ttlCharge_le_h (z h : Int) : ttlCharge z h <= h := by
  unfold ttlCharge
  split
  · next hle => exact hle
  · exact Int.le_refl h

theorem ttlCharge_nonneg {z h : Int} (hz : 0 <= z) (hh : 0 <= h) : 0 <= ttlCharge z h := by
  unfold ttlCharge
  split
  · exact hz
  · exact hh

theorem ttlCharge_comm (z h : Int) : ttlCharge z h = ttlCharge h z := by
  unfold ttlCharge
  split
  · next h1 =>
    split
    · next h2 => exact Int.le_antisymm h1 h2
    · rfl
  · next hn1 =>
    split
    · rfl
    · next hn2 => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hn1)) hn2

theorem ttlCharge_idem (x : Int) : ttlCharge x x = x := by
  unfold ttlCharge
  split
  · rfl
  · next hn => exact absurd (Int.le_refl x) hn

theorem ttlCharge_zero_timeout (z : Int) (hz : 0 <= z) : ttlCharge z 0 = 0 := by
  unfold ttlCharge
  split
  · next h0 => exact Int.le_antisymm h0 hz
  · rfl

theorem ttlCharge_shift (z h c : Int) :
    ttlCharge (z + c) (h + c) = ttlCharge z h + c := by
  unfold ttlCharge
  split
  · next h1 =>
    have h0 := Int.sub_le_sub_right h1 c
    rw [Int.add_sub_cancel, Int.add_sub_cancel] at h0
    split
    · rfl
    · next hn => exact absurd h0 hn
  · next hn1 =>
    split
    · next h0 => exact absurd (Int.add_le_add_right h0 c) hn1
    · rfl

theorem ttlCharge_mono_z {z1 z2 h : Int} (hz : z1 <= z2) : ttlCharge z1 h <= ttlCharge z2 h := by
  unfold ttlCharge
  split
  · next h1 =>
    split
    · exact hz
    · exact h1
  · next hn1 =>
    split
    · next h2 => exact absurd (Int.le_trans hz h2) hn1
    · exact Int.le_refl h

theorem ttlCharge_mono_h {z h1 h2 : Int} (hh : h1 <= h2) : ttlCharge z h1 <= ttlCharge z h2 := by
  rw [ttlCharge_comm z h1, ttlCharge_comm z h2]
  exact ttlCharge_mono_z hh

theorem overloadBacklog_sample : overloadBacklog 30 20 12 4 2 = 24 := rfl

theorem excessRate_sample : excessRate 30 20 = 10 := rfl

theorem drainSlack_sample : drainSlack 20 12 = 8 := rfl

theorem ttlCharge_sample : ttlCharge 10 6 = 6 := rfl

end SaltLlmOverloadDrainBound
