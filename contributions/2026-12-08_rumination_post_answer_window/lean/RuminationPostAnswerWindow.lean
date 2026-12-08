/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11290
  Liew, Abdul Majeed & Tan — Post-Answer Rumination Window Conservation
  (20 theorems, Init-only).
-/

namespace RuminationPostAnswerWindow

def tPost (tStable tEnd : Int) : Int := tEnd - tStable

def tTotal (tStable tEnd : Int) : Int := tStable + tPost tStable tEnd

def accDrop (accBase accSteer : Int) : Int := accBase - accSteer

theorem tTotal_conserved (tStable tEnd : Int) : tTotal tStable tEnd = tEnd := by
  unfold tTotal tPost
  rw [@Int.sub_eq_add_neg tEnd tStable, Int.add_comm tEnd (-tStable)]
  rw [<- Int.add_assoc tStable (-tStable) tEnd, Int.add_right_neg, Int.zero_add]

theorem tPost_nonneg {tStable tEnd : Int} (h : tStable <= tEnd) : 0 <= tPost tStable tEnd :=
  Int.sub_nonneg_of_le h

theorem tPost_zero_rumination (t : Int) : tPost t t = 0 := Int.sub_self t

theorem tPost_le_end {tStable tEnd : Int} (h : 0 <= tStable) : tPost tStable tEnd <= tEnd :=
  Int.sub_le_self tEnd h

theorem tPost_zero_pre (tEnd : Int) : tPost 0 tEnd = tEnd := Int.sub_zero tEnd

theorem tPost_mono_end {tStable e1 e2 : Int} (h : e1 <= e2) :
    tPost tStable e1 <= tPost tStable e2 := Int.sub_le_sub_right h tStable

theorem tPost_anti_stable {s1 s2 tEnd : Int} (h : s1 <= s2) :
    tPost s2 tEnd <= tPost s1 tEnd := Int.sub_le_sub_left h tEnd

theorem tPost_shift (tStable tEnd c : Int) :
    tPost (tStable + c) (tEnd + c) = tPost tStable tEnd := Int.add_sub_add_right tEnd c tStable

theorem tPost_split_mid (a b c : Int) : tPost a b + tPost b c = tPost a c := by
  unfold tPost
  rw [Int.add_comm (b - a) (c - b)]
  rw [@Int.sub_eq_add_neg c b, @Int.sub_eq_add_neg b a, @Int.sub_eq_add_neg c a]
  rw [Int.add_assoc c (-b) (b + -a), <- Int.add_assoc (-b) b (-a), Int.add_left_neg, Int.zero_add]

theorem accDrop_safe {accBase accSteer eps : Int} (h : accBase - eps <= accSteer) :
    accDrop accBase accSteer <= eps := by
  unfold accDrop
  have hs := Int.sub_le_sub_left h accBase
  rw [@Int.sub_eq_add_neg accBase (accBase - eps), @Int.neg_sub accBase eps] at hs
  rw [@Int.sub_eq_add_neg eps accBase, Int.add_comm eps (-accBase)] at hs
  rw [<- Int.add_assoc accBase (-accBase) eps, Int.add_right_neg, Int.zero_add] at hs
  exact hs

theorem accDrop_no_regret {accBase accSteer : Int} (h : accBase <= accSteer) :
    accDrop accBase accSteer <= 0 := Int.sub_nonpos_of_le h

theorem accDrop_equal (a : Int) : accDrop a a = 0 := Int.sub_self a

theorem accDrop_mono_base {b1 b2 s : Int} (h : b1 <= b2) : accDrop b1 s <= accDrop b2 s :=
  Int.sub_le_sub_right h s

theorem accDrop_anti_steer {b s1 s2 : Int} (h : s1 <= s2) : accDrop b s2 <= accDrop b s1 :=
  Int.sub_le_sub_left h b

theorem tTotal_mono_end {tStable e1 e2 : Int} (h : e1 <= e2) :
    tTotal tStable e1 <= tTotal tStable e2 := by
  rw [tTotal_conserved, tTotal_conserved]
  exact h

theorem tTotal_zero_pre (tEnd : Int) : tTotal 0 tEnd = tEnd := tTotal_conserved 0 tEnd

theorem tPost_sample : tPost 120 480 = 360 := rfl

theorem tPost_sample_zero : tPost 300 300 = 0 := rfl

theorem tTotal_sample : tTotal 120 480 = 480 := rfl

theorem accDrop_sample : accDrop 80 78 = 2 := rfl

end RuminationPostAnswerWindow
