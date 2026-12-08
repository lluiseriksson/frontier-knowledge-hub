/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11599
  Wenrui Xu — Uncertainty Reveals Repairability at Tool-Selection Boundaries
  (20 theorems, Init-only).
-/

namespace ToolSelectionRepairNetMass

def indR (cb cs : Nat) : Nat := (1 - cb) * cs

def indD (cb cs : Nat) : Nat := cb * (1 - cs)

def netMassUnit (r d : Int) : Int := r - d

def spendSaveSum (uSel uTot : Nat) : Nat := uSel + (uTot - uSel)

theorem indR_zero_when_cb_one (cs : Nat) : indR 1 cs = 0 := by
  unfold indR
  rw [Nat.sub_self, Nat.zero_mul]

theorem indR_zero_when_cs_zero (cb : Nat) : indR cb 0 = 0 :=
  Nat.mul_zero (1 - cb)

theorem indR_one_one : indR 0 1 = 1 := rfl

theorem indD_zero_when_cb_zero (cs : Nat) : indD 0 cs = 0 := by
  unfold indD
  rw [Nat.zero_mul]

theorem indD_zero_when_cs_one (cb : Nat) : indD cb 1 = 0 := by
  unfold indD
  rw [Nat.sub_self, Nat.mul_zero]

theorem indD_one_zero : indD 1 0 = 1 := rfl

theorem indR_mul_indD_zero (cb cs : Nat) : indR cb cs * indD cb cs = 0 := by
  cases cb with
  | zero => rw [indD_zero_when_cb_zero, Nat.mul_zero]
  | succ n =>
    unfold indR
    have hs : 1 - Nat.succ n = 0 := Nat.sub_eq_zero_of_le (Nat.succ_le_succ (Nat.zero_le n))
    rw [hs, Nat.zero_mul, Nat.zero_mul]

theorem ind_conservation_00 : ((indR 0 0 : Int) - indD 0 0) = (0 : Int) - 0 := rfl

theorem ind_conservation_01 : ((indR 0 1 : Int) - indD 0 1) = (1 : Int) - 0 := rfl

theorem ind_conservation_10 : ((indR 1 0 : Int) - indD 1 0) = (0 : Int) - 1 := rfl

theorem ind_conservation_11 : ((indR 1 1 : Int) - indD 1 1) = (1 : Int) - 1 := rfl

theorem netMassUnit_antisymm (r d : Int) : netMassUnit r d = -(netMassUnit d r) :=
  (Int.neg_sub d r).symm

theorem netMassUnit_zero_damage (r : Int) : netMassUnit r 0 = r := Int.sub_zero r

theorem netMassUnit_zero_repair (d : Int) : netMassUnit 0 d = -d := Int.zero_sub d

theorem netMassUnit_balanced (x : Int) : netMassUnit x x = 0 := Int.sub_self x

theorem netMassUnit_mono_r {r1 r2 d : Int} (h : r1 <= r2) :
    netMassUnit r1 d <= netMassUnit r2 d :=
  Int.sub_le_sub_right h d

theorem netMassUnit_anti_d {r d1 d2 : Int} (h : d1 <= d2) :
    netMassUnit r d2 <= netMassUnit r d1 :=
  Int.sub_le_sub_left h r

theorem spendSaveSum_eq_total {uSel uTot : Nat} (h : uSel <= uTot) :
    spendSaveSum uSel uTot = uTot :=
  Nat.add_sub_cancel' h

theorem spendSaveSum_zero (uTot : Nat) : spendSaveSum 0 uTot = uTot := by
  unfold spendSaveSum
  rw [Nat.sub_zero, Nat.zero_add]

theorem spendSaveSum_full (uTot : Nat) : spendSaveSum uTot uTot = uTot := by
  unfold spendSaveSum
  rw [Nat.sub_self, Nat.add_zero]

end ToolSelectionRepairNetMass
