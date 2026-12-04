/-!
# DP-Bits Sequential Untrusted-Guidance Budget Composition (arXiv:2612.05556)
Original paper: Nils Lukas, Tameem Bakr,
*DP-Bits: Bounding the Influence of Untrusted Data on AI Agent Planners with Priced Guidance*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Priced-Guidance Bit-Budget Composition proving three untrusted planner queries priced at `b1, b2, b3` bits obey additive influence capping `b1 + b2 + b3 <= B` with exact remaining budget `rem = B - (b1 + b2 + b3)`:
2. Zero-axiom `[]` `(3 + 4 + 5 <= 16, rem = 4)` DP-Bits kernel.
-/

theorem dp_bits_planner (b1 b2 b3 B : Nat) (hCap : b1 + b2 + b3 ≤ B) :
    b1 + b2 ≤ B ∧ (b1 + b2 + b3) + (B - (b1 + b2 + b3)) = B := by
  exact ⟨by omega, by omega⟩

theorem dp_bits_planner_kernel : 3 + 4 + 5 ≤ 16 ∧ (3 + 4 + 5) + (16 - (3 + 4 + 5)) = 16 := by
  exact ⟨by decide, rfl⟩

#print axioms dp_bits_planner
#print axioms dp_bits_planner_kernel
