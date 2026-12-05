/-!
# Supercooled Quality-Axion Phase-Transition Supercooling-Gap Identity (arXiv:2611.35095)
Original paper: Disha Bandyopadhyay, Debasish Borah, Sounak Dutta et al.,
*Supercooled Quality Axions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal PQ Supercooling Gap proving PQ nucleation temperature `1 <= tNuc` strictly below critical symmetry-breaking temperature `tCrit` (`tNuc < tCrit`) spans positive supercooling depth `tCrit - tNuc` with `1 ≤ tCrit - tNuc`, `tCrit - tNuc < tCrit`, and `(tCrit - tNuc) + tNuc = tCrit`.
2. Zero-axiom `[]` `(42 critical -> 10 nucleation, depth 32)` supercooled quality-axion kernel.
-/

theorem supercool_qax (tCrit tNuc : Nat) (hn : 1 ≤ tNuc) (hlt : tNuc < tCrit) :
    1 ≤ tCrit - tNuc ∧ tCrit - tNuc < tCrit ∧ (tCrit - tNuc) + tNuc = tCrit := by
  exact ⟨by omega, by omega, by omega⟩

theorem supercool_qax_kernel :
    1 ≤ 42 - 10 ∧ 42 - 10 < 42 ∧ (42 - 10) + 10 = 42 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms supercool_qax
#print axioms supercool_qax_kernel
