/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11582
  Andres-Martinez et al. — Fault-Tolerant Compilation of Guppy Programs
  (20 theorems, Init-only).
-/

namespace GuppyQecBudgetAccumulator

def stepCost (acc cost : Nat) : Nat := acc + cost

def mirroredCost (tGates cxGates : Nat) : Nat := 2 * (tGates + cxGates)

def qecReset (acc thr : Nat) : Nat := if thr <= acc then 0 else acc

def steanePhysicalQubits (nBlocks : Nat) : Nat := 7 * nBlocks

theorem hhl_single_cost_eq : 14 + 15 = 29 := rfl

theorem hhl_mirrored_cost_eq : mirroredCost 14 15 = 58 := rfl

theorem hhl_qec_decomp_15 : 3 * 15 + 13 = 58 := rfl

theorem hhl_rem_lt_15 : (13 : Nat) < 15 := by decide

theorem hhl_weighted_cost_eq : 28 * 2 + 30 = 86 := rfl

theorem steane_12_blocks_qubits : steanePhysicalQubits 12 = 84 := rfl

theorem steane_5_blocks_qubits : steanePhysicalQubits 5 = 35 := rfl

theorem stepCost_ge_acc (acc cost : Nat) : acc <= stepCost acc cost :=
  Nat.le_add_right acc cost

theorem stepCost_ge_cost (acc cost : Nat) : cost <= stepCost acc cost :=
  Nat.le_add_left cost acc

theorem stepCost_zero_right (acc : Nat) : stepCost acc 0 = acc :=
  Nat.add_zero acc

theorem stepCost_zero_left (cost : Nat) : stepCost 0 cost = cost :=
  Nat.zero_add cost

theorem stepCost_monotone_acc {a1 a2 c : Nat} (h : a1 <= a2) :
    stepCost a1 c <= stepCost a2 c :=
  Nat.add_le_add_right h c

theorem stepCost_monotone_cost {a c1 c2 : Nat} (h : c1 <= c2) :
    stepCost a c1 <= stepCost a c2 :=
  Nat.add_le_add_left h a

theorem stepCost_assoc (a c1 c2 : Nat) :
    stepCost (stepCost a c1) c2 = stepCost a (c1 + c2) :=
  Nat.add_assoc a c1 c2

theorem qecReset_nonneg (acc thr : Nat) : 0 <= qecReset acc thr :=
  Nat.zero_le _

theorem qecReset_lt_thr {acc thr : Nat} (hthr : 0 < thr) :
    qecReset acc thr < thr := by
  unfold qecReset
  split
  · next _h => exact hthr
  · next h => exact Nat.lt_of_not_le h

theorem qecReset_zero (thr : Nat) : qecReset 0 thr = 0 := by
  unfold qecReset
  split <;> rfl

theorem qecReset_self (thr : Nat) : qecReset thr thr = 0 := by
  unfold qecReset
  split
  · rfl
  · next h => exact absurd (Nat.le_refl thr) h

theorem mirroredCost_symm (a b : Nat) : mirroredCost a b = mirroredCost b a := by
  unfold mirroredCost
  rw [Nat.add_comm]

theorem steanePhysicalQubits_add (m n : Nat) :
    steanePhysicalQubits (m + n) = steanePhysicalQubits m + steanePhysicalQubits n :=
  Nat.mul_add 7 m n

end GuppyQecBudgetAccumulator
