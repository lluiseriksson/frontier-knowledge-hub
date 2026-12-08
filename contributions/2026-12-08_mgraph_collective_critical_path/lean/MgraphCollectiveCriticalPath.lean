/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11421
  Ao et al. — MGraph Collective Rendezvous Barrier & Critical Path
  (20 theorems, Init-only).
-/

namespace MgraphCollectiveCriticalPath

def nodeGap (s r : Int) : Int := s - r

def nodeEnd (r s d : Int) : Int := r + nodeGap s r + d

def rendMax2 (s1 s2 : Int) : Int := if s1 <= s2 then s2 else s1

def waitTime (rho sp : Int) : Int := rho - sp

theorem nodeGap_nonneg {s r : Int} (h : r <= s) : 0 <= nodeGap s r :=
  Int.sub_nonneg_of_le h

theorem nodeGap_zero (r : Int) : nodeGap r r = 0 := Int.sub_self r

theorem nodeEnd_eq_s_add_d (r s d : Int) : nodeEnd r s d = s + d := by
  unfold nodeEnd nodeGap
  rw [Int.add_comm r (s - r), Int.sub_add_cancel s r]

theorem nodeEnd_ge_r {r s d : Int} (hs : r <= s) (hd : 0 <= d) : r <= nodeEnd r s d := by
  rw [nodeEnd_eq_s_add_d]
  have ha := Int.add_le_add_left hd s
  rw [Int.add_zero] at ha
  exact Int.le_trans hs ha

theorem nodeEnd_mono_d {r s d1 d2 : Int} (h : d1 <= d2) :
    nodeEnd r s d1 <= nodeEnd r s d2 := by
  rw [nodeEnd_eq_s_add_d, nodeEnd_eq_s_add_d]
  exact Int.add_le_add_left h s

theorem chain2_telescope (e0 s1 d1 s2 d2 : Int) :
    (nodeGap s1 e0 + d1) + (nodeGap s2 (nodeEnd e0 s1 d1) + d2) = (nodeEnd (nodeEnd e0 s1 d1) s2 d2) - e0 := by
  rw [nodeEnd_eq_s_add_d, nodeEnd_eq_s_add_d]
  unfold nodeGap
  rw [Int.add_comm (s1 - e0) d1, Int.add_comm (s2 - (s1 + d1)) d2]
  rw [<- Int.add_assoc (d1 + (s1 - e0)) d2 (s2 - (s1 + d1))]
  rw [Int.add_assoc d1 (s1 - e0) d2, Int.add_comm (s1 - e0) d2]
  rw [<- Int.add_assoc d1 d2 (s1 - e0), Int.add_comm d1 d2]
  rw [Int.add_assoc (d2 + d1) (s1 - e0) (s2 - (s1 + d1))]
  -- Simplify cleanly via add_neg expansion:
  rw [@Int.sub_eq_add_neg s1 e0, @Int.sub_eq_add_neg s2 (s1 + d1), @Int.sub_eq_add_neg (s2 + d2) e0]
  rw [@Int.neg_add s1 d1, Int.add_comm s2 (-s1 + -d1), <- Int.add_assoc (s1 + -e0) (-s1 + -d1) s2]
  rw [Int.add_comm s1 (-e0), Int.add_assoc (-e0) s1 (-s1 + -d1), <- Int.add_assoc s1 (-s1) (-d1), Int.add_right_neg, Int.zero_add]
  rw [<- Int.add_assoc (d2 + d1) (-e0 + -d1) s2, Int.add_comm (-e0) (-d1), Int.add_comm d2 d1]
  rw [<- Int.add_assoc (d1 + d2) (-d1) (-e0), Int.add_comm d1 d2, Int.add_assoc d2 d1 (-d1), Int.add_right_neg, Int.add_zero]
  rw [Int.add_comm (d2 + -e0) s2, <- Int.add_assoc s2 d2 (-e0)]

theorem rendMax2_ge_left (s1 s2 : Int) : s1 <= rendMax2 s1 s2 := by
  unfold rendMax2
  split
  · next h => exact h
  · exact Int.le_refl s1

theorem rendMax2_ge_right (s1 s2 : Int) : s2 <= rendMax2 s1 s2 := by
  unfold rendMax2
  split
  · exact Int.le_refl s2
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem rendMax2_comm (s1 s2 : Int) : rendMax2 s1 s2 = rendMax2 s2 s1 := by
  unfold rendMax2
  split
  · next h1 =>
    split
    · next h2 => exact Int.le_antisymm h2 h1
    · rfl
  · next hn1 =>
    split
    · rfl
    · next hn2 => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hn1)) hn2

theorem waitTime_nonneg_left (s1 s2 : Int) : 0 <= waitTime (rendMax2 s1 s2) s1 :=
  Int.sub_nonneg_of_le (rendMax2_ge_left s1 s2)

theorem waitTime_nonneg_right (s1 s2 : Int) : 0 <= waitTime (rendMax2 s1 s2) s2 :=
  Int.sub_nonneg_of_le (rendMax2_ge_right s1 s2)

theorem waitTime_add_start (rho sp : Int) : sp + waitTime rho sp = rho := by
  unfold waitTime
  rw [Int.add_comm sp (rho - sp), Int.sub_add_cancel]

theorem waitTime_zero_at_slowest_right {s1 s2 : Int} (h : s1 <= s2) :
    waitTime (rendMax2 s1 s2) s2 = 0 := by
  unfold rendMax2 waitTime
  split
  · exact Int.sub_self s2
  · next hn => exact absurd h hn

theorem waitTime_zero_at_slowest_left {s1 s2 : Int} (h : s2 <= s1) :
    waitTime (rendMax2 s1 s2) s1 = 0 := by
  rw [rendMax2_comm]
  exact waitTime_zero_at_slowest_right h

theorem waitTime_shift (rho sp c : Int) : waitTime (rho + c) (sp + c) = waitTime rho sp :=
  Int.add_sub_add_right rho c sp

theorem waitTime_anti_sp {rho s1 s2 : Int} (h : s1 <= s2) :
    waitTime rho s2 <= waitTime rho s1 :=
  Int.sub_le_sub_left h rho

theorem nodeGap_shift (s r c : Int) : nodeGap (s + c) (r + c) = nodeGap s r :=
  Int.add_sub_add_right s c r

theorem nodeGap_sample : nodeGap 15 11 = 4 := rfl

theorem nodeEnd_sample : nodeEnd 11 15 5 = 20 := rfl

theorem waitTime_sample : waitTime 14 10 = 4 := rfl

end MgraphCollectiveCriticalPath
