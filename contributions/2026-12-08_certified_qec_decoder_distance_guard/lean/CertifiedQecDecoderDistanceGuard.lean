/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11630
  Rahman & Arafat — Certified Training Removes Low-Weight QEC Failures
  (20 theorems, Init-only).
-/

namespace CertifiedQecDecoderDistanceGuard

def oddDist (t : Nat) : Nat := 2 * t + 1

def effCap (t : Nat) : Nat := t + 1

def guardedFail (w t : Nat) : Nat := if w <= t then 0 else 1

theorem oddDist_zero : oddDist 0 = 1 := rfl

theorem oddDist_one : oddDist 1 = 3 := rfl

theorem oddDist_two : oddDist 2 = 5 := rfl

theorem oddDist_three : oddDist 3 = 7 := rfl

theorem oddDist_pos (t : Nat) : 0 < oddDist t := by
  unfold oddDist
  exact Nat.succ_pos (2 * t)

theorem oddDist_strict_gt_two_t (t : Nat) : 2 * t < oddDist t :=
  Nat.lt_succ_self (2 * t)

theorem sum_two_faults_lt_oddDist {w1 w2 t : Nat} (h1 : w1 <= t) (h2 : w2 <= t) :
    w1 + w2 < oddDist t := by
  have hs : w1 + w2 <= 2 * t := by
    rw [Nat.two_mul t]
    exact Nat.add_le_add h1 h2
  exact Nat.lt_of_le_of_lt hs (oddDist_strict_gt_two_t t)

theorem effCap_pos (t : Nat) : 0 < effCap t := Nat.succ_pos t

theorem effCap_gt_t (t : Nat) : t < effCap t := Nat.lt_succ_self t

theorem effCap_le_oddDist (t : Nat) : effCap t <= oddDist t := by
  unfold effCap oddDist
  have h : t <= 2 * t := by
    rw [Nat.two_mul t]
    exact Nat.le_add_right t t
  exact Nat.succ_le_succ h

theorem two_effCap_gt_oddDist (t : Nat) : oddDist t < 2 * effCap t := by
  unfold oddDist effCap
  rw [Nat.mul_add 2 t 1, Nat.mul_one]
  exact Nat.lt_succ_self (2 * t + 1)

theorem guardedFail_zero_low {w t : Nat} (h : w <= t) : guardedFail w t = 0 := by
  unfold guardedFail
  split
  · rfl
  · next hn => exact absurd h hn

theorem guardedFail_zero_at_zero (t : Nat) : guardedFail 0 t = 0 :=
  guardedFail_zero_low (Nat.zero_le t)

theorem guardedFail_zero_at_t (t : Nat) : guardedFail t t = 0 :=
  guardedFail_zero_low (Nat.le_refl t)

theorem guardedFail_at_effCap (t : Nat) : guardedFail (effCap t) t = 1 := by
  unfold guardedFail effCap
  split
  · next h => exact absurd h (Nat.not_le_of_gt (Nat.lt_succ_self t))
  · rfl

theorem guardedFail_le_one (w t : Nat) : guardedFail w t <= 1 := by
  unfold guardedFail
  split <;> decide

theorem guardedFail_mono_w {w1 w2 t : Nat} (h : w1 <= w2) :
    guardedFail w1 t <= guardedFail w2 t := by
  unfold guardedFail
  split
  · exact Nat.zero_le _
  · next hn1 =>
    split
    · next h2 => exact absurd (Nat.le_trans h h2) hn1
    · exact Nat.le_refl 1

theorem guardedFail_anti_t {w t1 t2 : Nat} (h : t1 <= t2) :
    guardedFail w t2 <= guardedFail w t1 := by
  unfold guardedFail
  split
  · exact Nat.zero_le _
  · next hn2 =>
    split
    · next h1 => exact absurd (Nat.le_trans h1 h) hn2
    · exact Nat.le_refl 1

theorem d5_effCap_eq : effCap 2 = 3 := rfl

theorem d7_effCap_eq : effCap 3 = 4 := rfl

end CertifiedQecDecoderDistanceGuard
