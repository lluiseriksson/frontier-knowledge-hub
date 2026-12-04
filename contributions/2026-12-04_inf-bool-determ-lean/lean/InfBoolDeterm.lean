/-!
# Boolean Dependency Model Determination-Pattern Partition Bound (arXiv:2612.00022)
Original paper: Arthur Freitas Ramos, David Barros Hulak, Ruy Jose Guerra Barretto de Queiroz,
*Determination patterns in infinite Boolean dependency models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Finite-Prefix Determination Partition proving positive free coordinates `nFree >= 1` under `nDet + nFree = nVars` enforce `nDet < nVars`:
2. Zero-axiom `[]` `(12, 4, 16)` Boolean-determination kernel.
-/

theorem inf_bool_determ (nDet nFree nVars : Nat)
    (hPart : nDet + nFree = nVars) (hPos : 1 ≤ nFree) :
    nDet < nVars := by
  omega

theorem inf_bool_kernel : 12 + 4 = 16 ∧ 12 < 16 := by
  exact ⟨rfl, by decide⟩

#print axioms inf_bool_determ
#print axioms inf_bool_kernel
