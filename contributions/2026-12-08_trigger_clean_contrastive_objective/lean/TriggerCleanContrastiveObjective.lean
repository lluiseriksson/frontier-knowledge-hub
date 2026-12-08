/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11588
  Baroian et al. — Obfuscation as the Next Stage of Prompt Injections
  (20 theorems, Init-only).
-/

namespace TriggerCleanContrastiveObjective

def injObj10 (lce alpha10 lklClean lklPost : Int) : Int :=
  100 * lce + alpha10 * (10 * lklClean + lklPost)

def marginHinge (m delta : Int) : Int :=
  if delta <= m then m - delta else 0

def rampNum (t halfT : Nat) : Nat :=
  if halfT <= t then halfT else t

theorem injObj10_at_zero_alpha (lce lklClean lklPost : Int) :
    injObj10 lce 0 lklClean lklPost = 100 * lce := by
  unfold injObj10
  rw [Int.zero_mul, Int.add_zero]

theorem injObj10_at_full_alpha (lce lklClean lklPost : Int) :
    injObj10 lce 10 lklClean lklPost = 100 * lce + 10 * (10 * lklClean + lklPost) := rfl

theorem injObj10_zero_kl (lce alpha10 : Int) :
    injObj10 lce alpha10 0 0 = 100 * lce := by
  unfold injObj10
  rw [Int.mul_zero, Int.add_zero, Int.mul_zero, Int.add_zero]

theorem injObj10_ge_ce {lce alpha10 lklClean lklPost : Int}
    (ha : 0 <= alpha10) (hc : 0 <= lklClean) (hp : 0 <= lklPost) :
    100 * lce <= injObj10 lce alpha10 lklClean lklPost := by
  unfold injObj10
  have h10 : 0 <= 10 * lklClean := Int.mul_nonneg (by decide) hc
  have hsum : 0 <= 10 * lklClean + lklPost := Int.add_nonneg h10 hp
  have hterm : 0 <= alpha10 * (10 * lklClean + lklPost) := Int.mul_nonneg ha hsum
  have hle : 100 * lce + 0 <= 100 * lce + alpha10 * (10 * lklClean + lklPost) :=
    Int.add_le_add_left hterm (100 * lce)
  rw [Int.add_zero] at hle
  exact hle

theorem injObj10_nonneg {lce alpha10 lklClean lklPost : Int}
    (hce : 0 <= lce) (ha : 0 <= alpha10) (hc : 0 <= lklClean) (hp : 0 <= lklPost) :
    0 <= injObj10 lce alpha10 lklClean lklPost :=
  Int.le_trans (Int.mul_nonneg (by decide) hce) (injObj10_ge_ce ha hc hp)

theorem injObj10_mono_ce {l1 l2 a c p : Int} (h : l1 <= l2) :
    injObj10 l1 a c p <= injObj10 l2 a c p := by
  unfold injObj10
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left h (by decide)) _

theorem injObj10_mono_alpha {lce a1 a2 c p : Int}
    (ha : a1 <= a2) (hc : 0 <= c) (hp : 0 <= p) :
    injObj10 lce a1 c p <= injObj10 lce a2 c p := by
  unfold injObj10
  have hs : 0 <= 10 * c + p := Int.add_nonneg (Int.mul_nonneg (by decide) hc) hp
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right ha hs) (100 * lce)

theorem injObj10_upper_at_full {lce alpha10 c p : Int}
    (ha : alpha10 <= 10) (hc : 0 <= c) (hp : 0 <= p) :
    injObj10 lce alpha10 c p <= injObj10 lce 10 c p :=
  injObj10_mono_alpha ha hc hp

theorem marginHinge_nonneg (m d : Int) : 0 <= marginHinge m d := by
  unfold marginHinge
  split
  · next h => exact Int.sub_nonneg_of_le h
  · next _ => exact Int.le_refl 0

theorem marginHinge_zero_when_ge {m d : Int} (h : m < d) :
    marginHinge m d = 0 := by
  unfold marginHinge
  split
  · next hle => exact absurd h (Int.not_lt_of_ge hle)
  · rfl

theorem marginHinge_at_eq (m : Int) : marginHinge m m = 0 := by
  unfold marginHinge
  split
  · exact Int.sub_self m
  · next hn => exact absurd (Int.le_refl m) hn

theorem marginHinge_ge_diff (m d : Int) : m - d <= marginHinge m d := by
  unfold marginHinge
  split
  · next _ => exact Int.le_refl (m - d)
  · next h =>
    have hlt : m < d := Int.lt_of_not_ge h
    exact Int.sub_nonpos_of_le (Int.le_of_lt hlt)

theorem marginHinge_anti {m d1 d2 : Int} (hd : d1 <= d2) :
    marginHinge m d2 <= marginHinge m d1 := by
  unfold marginHinge
  split
  · next h2 =>
    have h1 : d1 <= m := Int.le_trans hd h2
    split
    · exact Int.sub_le_sub_left hd m
    · next hn1 => exact absurd h1 hn1
  · next _ =>
    split
    · next h1 => exact Int.sub_nonneg_of_le h1
    · exact Int.le_refl 0

theorem rampNum_le_cap (t halfT : Nat) : rampNum t halfT <= halfT := by
  unfold rampNum
  split
  · next _ => exact Nat.le_refl halfT
  · next h => exact Nat.le_of_lt (Nat.lt_of_not_le h)

theorem rampNum_le_t (t halfT : Nat) : rampNum t halfT <= t := by
  unfold rampNum
  split
  · next h => exact h
  · next _ => exact Nat.le_refl t

theorem rampNum_at_zero (halfT : Nat) : rampNum 0 halfT = 0 := by
  unfold rampNum
  split
  · next h => exact Nat.le_antisymm h (Nat.zero_le _)
  · next _ => rfl

theorem rampNum_at_cap (halfT : Nat) : rampNum halfT halfT = halfT := by
  unfold rampNum
  split
  · rfl
  · next hn => exact absurd (Nat.le_refl halfT) hn

theorem rampNum_monotone {t1 t2 halfT : Nat} (h : t1 <= t2) :
    rampNum t1 halfT <= rampNum t2 halfT := by
  unfold rampNum
  split
  · next h1 =>
    have h2 : halfT <= t2 := Nat.le_trans h1 h
    split
    · exact Nat.le_refl _
    · next hn2 => exact absurd h2 hn2
  · next hn1 =>
    split
    · exact Nat.le_of_lt (Nat.lt_of_not_le hn1)
    · exact h

theorem injObj10_sample : injObj10 1 10 2 5 = 350 := rfl

theorem marginHinge_sample : marginHinge 3 1 = 2 := rfl

end TriggerCleanContrastiveObjective
