/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11224
  Guo, Zhu, Chen, Wei, Tian, Liu & Wang — UAV Visibility Rate & Drift Hinge
  (20 theorems, Init-only).
-/

namespace UavVisibilityRecoveryBounds

def visSum (v1 v2 : Int) : Int := v1 + v2

def durSum (d1 d2 : Int) : Int := d1 + d2

def occGap (d v : Int) : Int := d - v

def driftHinge (dk d0 : Int) : Int := if d0 <= dk then dk - d0 else 0

theorem visSum_nonneg {v1 v2 : Int} (h1 : 0 <= v1) (h2 : 0 <= v2) : 0 <= visSum v1 v2 :=
  Int.add_nonneg h1 h2

theorem visSum_le_durSum {v1 v2 d1 d2 : Int} (h1 : v1 <= d1) (h2 : v2 <= d2) :
    visSum v1 v2 <= durSum d1 d2 :=
  Int.add_le_add h1 h2

theorem occGap_conserved (d v : Int) : visSum v (occGap d v) = d := by
  unfold visSum occGap
  rw [Int.add_comm v (d - v), Int.sub_add_cancel]

theorem occGap_two_conserved (d1 d2 v1 v2 : Int) :
    visSum v1 v2 + (occGap d1 v1 + occGap d2 v2) = durSum d1 d2 := by
  unfold visSum occGap durSum
  rw [@Int.sub_eq_add_neg d1 v1, @Int.sub_eq_add_neg d2 v2]
  rw [Int.add_assoc v1 v2 ((d1 + -v1) + (d2 + -v2))]
  rw [Int.add_comm v2 ((d1 + -v1) + (d2 + -v2)), Int.add_assoc (d1 + -v1) (d2 + -v2) v2]
  rw [Int.add_assoc d2 (-v2) v2, Int.add_left_neg, Int.add_zero]
  rw [Int.add_comm d1 (-v1), Int.add_assoc (-v1) d1 d2, <- Int.add_assoc v1 (-v1) (d1 + d2), Int.add_right_neg, Int.zero_add]

theorem occGap_nonneg {d v : Int} (h : v <= d) : 0 <= occGap d v :=
  Int.sub_nonneg_of_le h

theorem occGap_zero_occ (d : Int) : occGap d d = 0 := Int.sub_self d

theorem occGap_full_occ (d : Int) : occGap d 0 = d := Int.sub_zero d

theorem visSum_symm (v1 v2 : Int) : visSum v1 v2 = visSum v2 v1 := Int.add_comm v1 v2

theorem driftHinge_nonneg (dk d0 : Int) : 0 <= driftHinge dk d0 := by
  unfold driftHinge
  split
  · next h => exact Int.sub_nonneg_of_le h
  · exact Int.le_refl 0

theorem driftHinge_ge_diff (dk d0 : Int) : dk - d0 <= driftHinge dk d0 := by
  unfold driftHinge
  split
  · exact Int.le_refl _
  · next hn => exact Int.sub_nonpos_of_le (Int.le_of_lt (Int.lt_of_not_ge hn))

theorem driftHinge_zero_improve {dk d0 : Int} (h : dk <= d0) :
    driftHinge dk d0 = 0 := by
  unfold driftHinge
  split
  · next h0 =>
    have heq : dk - d0 = 0 := by
      have ha := Int.sub_nonpos_of_le h
      have hb := Int.sub_nonneg_of_le h0
      exact Int.le_antisymm ha hb
    exact heq
  · rfl

theorem driftHinge_eq_diff {dk d0 : Int} (h : d0 <= dk) :
    driftHinge dk d0 = dk - d0 := by
  unfold driftHinge
  split
  · rfl
  · next hn => exact absurd h hn

theorem driftHinge_self (d : Int) : driftHinge d d = 0 := by
  rw [driftHinge_eq_diff (Int.le_refl d), Int.sub_self]

theorem driftHinge_shift (dk d0 c : Int) :
    driftHinge (dk + c) (d0 + c) = driftHinge dk d0 := by
  unfold driftHinge
  split
  · next h =>
    have h0 := Int.sub_le_sub_right h c
    rw [Int.add_sub_cancel, Int.add_sub_cancel] at h0
    split
    · rw [Int.add_sub_add_right]
    · next hn => exact absurd h0 hn
  · next hn =>
    split
    · next h0 => exact absurd (Int.add_le_add_right h0 c) hn
    · rfl

theorem driftHinge_mono_dk {k1 k2 d0 : Int} (hk : k1 <= k2) :
    driftHinge k1 d0 <= driftHinge k2 d0 := by
  unfold driftHinge
  split
  · next h1 =>
    split
    · exact Int.sub_le_sub_right hk d0
    · next hn2 => exact absurd (Int.le_trans h1 hk) hn2
  · next hn1 =>
    split
    · next h2 => exact Int.sub_nonneg_of_le h2
    · exact Int.le_refl 0

theorem driftHinge_anti_d0 {dk a b : Int} (h : a <= b) :
    driftHinge dk b <= driftHinge dk a := by
  unfold driftHinge
  split
  · next h1 =>
    split
    · exact Int.sub_le_sub_left h dk
    · next hn2 => exact absurd (Int.le_trans h h1) hn2
  · split
    · next h2 => exact Int.sub_nonneg_of_le h2
    · exact Int.le_refl 0

theorem occGap_shift (d v c : Int) : occGap (d + c) (v + c) = occGap d v :=
  Int.add_sub_add_right d c v

theorem visSum_sample : visSum 4 7 = 11 := rfl

theorem occGap_sample : occGap 10 7 = 3 := rfl

theorem driftHinge_sample : driftHinge 9 6 = 3 := rfl

end UavVisibilityRecoveryBounds
