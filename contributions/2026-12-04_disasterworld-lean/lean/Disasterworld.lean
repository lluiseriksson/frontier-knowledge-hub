/-!
# DisasterWorld Post-Disaster Survivor-Search Progress Conservation (arXiv:2612.06219)
Original paper: Krrish Jain, Muyang Yan, Steven Brewer, Wenshan Wang, Seungchan Kim, Sebastian Scherer,
*DisasterWorld: A Benchmark for Survivor Search in Immediate Post-Disaster Response*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Search-and-Rescue Progress Conservation proving locating `1 <= found <= miss` additional survivors strictly shrinks missing count `miss - found < miss` while conserving total cohort `(loc + found) + (miss - found) = loc + miss`:
2. Zero-axiom `[]` `(12 + 8 = 20 -> 17 + 3 = 20)` DisasterWorld kernel.
-/

theorem disasterworld (loc miss found : Nat) (hPos : 1 ≤ found) (hLe : found ≤ miss) :
    miss - found < miss ∧ (loc + found) + (miss - found) = loc + miss := by
  exact ⟨by omega, by omega⟩

theorem disasterworld_kernel : 8 - 5 < 8 ∧ (12 + 5) + (8 - 5) = 12 + 8 := by
  exact ⟨by decide, rfl⟩

#print axioms disasterworld
#print axioms disasterworld_kernel
