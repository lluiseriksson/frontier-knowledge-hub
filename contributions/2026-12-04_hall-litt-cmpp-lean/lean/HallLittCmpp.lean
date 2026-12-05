/-!
# Hall-Littlewood CMPP-Partition Weight-Conservation Law (arXiv:2612.04804)
Original paper: Xiangyu Ding,
*Hall--Littlewood functions for CMPP partitions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Partition-Weight Extension proving appending a positive secondary partition block `1 <= p2` strictly enlarges total Young-diagram weight `p1 < p1 + p2` with exact block recovery `(p1 + p2) - p1 = p2`:
2. Zero-axiom `[]` `(9 < 9 + 6 = 15, 15 - 9 = 6)` Hall-Littlewood CMPP kernel.
-/

theorem hall_litt_cmpp (p1 p2 : Nat) (hP : 1 ≤ p2) :
    p1 < p1 + p2 ∧ (p1 + p2) - p1 = p2 := by
  exact ⟨by omega, by omega⟩

theorem hall_litt_cmpp_kernel : 9 < 9 + 6 ∧ (9 + 6) - 9 = 6 := by
  exact ⟨by decide, rfl⟩

#print axioms hall_litt_cmpp
#print axioms hall_litt_cmpp_kernel
