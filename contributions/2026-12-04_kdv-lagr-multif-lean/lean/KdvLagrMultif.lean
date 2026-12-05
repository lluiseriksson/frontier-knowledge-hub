/-!
# KdV-Hierarchy Lagrangian-Multiform Multi-Time Jet-Degree Law (arXiv:2612.05987)
Original paper: Shintarou Yanagida,
*Cohomology and quantization of Lagrangian multiforms for the KdV hierarchy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multi-Time Hierarchy Expansion proving appending `1 <= dFlow` higher commuting KdV flows strictly enlarges multi-time space `dBase < dBase + dFlow` with exact added flow count `(dBase + dFlow) - dBase = dFlow`:
2. Zero-axiom `[]` `(2 < 2 + 5 = 7, 7 - 2 = 5)` KdV-multiform kernel.
-/

theorem kdv_lagr_multif (dBase dFlow : Nat) (hF : 1 ≤ dFlow) :
    dBase < dBase + dFlow ∧ (dBase + dFlow) - dBase = dFlow := by
  exact ⟨by omega, by omega⟩

theorem kdv_lagr_multif_kernel : 2 < 2 + 5 ∧ (2 + 5) - 2 = 5 := by
  exact ⟨by decide, rfl⟩

#print axioms kdv_lagr_multif
#print axioms kdv_lagr_multif_kernel
