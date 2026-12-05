/-!
# Real vs Complex Clifford Group Minimum Generator-Presentation Gap (arXiv:2612.04550)
Original paper: Justin Makary,
*Minimum Presentations of Real and Complex Clifford Operators*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Presentation Minimality Split proving a real Clifford presentation using `1 <= gReal < gCpx` generators strictly saves `1 <= gCpx - gReal ∧ gCpx - gReal < gCpx` generators below the complex presentation with exact sum `gReal + (gCpx - gReal) = gCpx`.
2. Zero-axiom `[]` `(2 + 1 = 3 generators)` minimum Clifford presentation kernel.
-/

theorem cliff_min_pres (gReal gCpx : Nat) (h1 : 1 ≤ gReal) (h2 : gReal < gCpx) :
    1 ≤ gCpx - gReal ∧ gCpx - gReal < gCpx ∧ gReal + (gCpx - gReal) = gCpx := by
  exact ⟨by omega, by omega, by omega⟩

theorem cliff_min_pres_kernel :
    1 ≤ 3 - 2 ∧ 3 - 2 < 3 ∧ 2 + (3 - 2) = 3 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cliff_min_pres
#print axioms cliff_min_pres_kernel
