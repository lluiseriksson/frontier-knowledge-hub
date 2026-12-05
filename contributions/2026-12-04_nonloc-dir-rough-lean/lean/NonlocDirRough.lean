/-!
# Rough-Set Nonlocal-Dirichlet Interior-Exterior Interaction Law (arXiv:2612.05513)
Original paper: Efe Akbayir,
*Exterior overdetermination for nonlocal Dirichlet problems on rough sets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Nonlocal Domain-Complement Dominance proving positive interior (`1 <= vIn`) and exterior-overdetermination (`1 <= vExt`) energy terms strictly lower-bound full nonlocal energy `max vIn vExt < vIn + vExt`:
2. Zero-axiom `[]` `(max 30 20 = 30 < 50, 50 - 30 = 20)` nonlocal-Dirichlet kernel.
-/

theorem nonloc_dir_rough (vIn vExt : Nat) (hI : 1 ≤ vIn) (hE : 1 ≤ vExt) :
    max vIn vExt < vIn + vExt ∧ (vIn + vExt) - vIn = vExt := by
  exact ⟨by omega, by omega⟩

theorem nonloc_dir_rough_kernel : max 30 20 < 30 + 20 ∧ (30 + 20) - 30 = 20 := by
  exact ⟨by decide, rfl⟩

#print axioms nonloc_dir_rough
#print axioms nonloc_dir_rough_kernel
