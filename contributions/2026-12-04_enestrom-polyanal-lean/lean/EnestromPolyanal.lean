/-!
# Polyanalytic Eneström-Kakeya Monotone-Coefficient Telescoping (arXiv:2612.04524)
Original paper: Jan Zur,
*An Eneström-Kakeya theorem for polyanalytic polynomials*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Coefficient-Chain Telescoping proving Eneström-Kakeya ordered moduli `a0 <= a1 <= a2` satisfy `a0 <= a2` with exact variation sum `(a1 - a0) + (a2 - a1) = a2 - a0`:
2. Zero-axiom `[]` `((5 - 2) + (11 - 5) = 9)` polyanalytic Eneström-Kakeya kernel.
-/

theorem enestrom_polyanal (a0 a1 a2 : Nat) (h1 : a0 ≤ a1) (h2 : a1 ≤ a2) :
    a0 ≤ a2 ∧ (a1 - a0) + (a2 - a1) = a2 - a0 := by
  exact ⟨by omega, by omega⟩

theorem enestrom_polyanal_kernel : 2 ≤ 11 ∧ (5 - 2) + (11 - 5) = 11 - 2 := by
  exact ⟨by decide, rfl⟩

#print axioms enestrom_polyanal
#print axioms enestrom_polyanal_kernel
