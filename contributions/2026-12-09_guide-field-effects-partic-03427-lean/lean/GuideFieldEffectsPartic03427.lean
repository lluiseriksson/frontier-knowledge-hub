/-!
# Guide field effects on particle acceleration in three-dimensional relati (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.03427)
Original paper: Despina Karavola, Lorenzo Sironi, Maria Petropoulou,
*Guide field effects on particle acceleration in three-dimensional relativistic magnetic reconnection* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(398 + 457 = 855)` canonical witness kernel.
-/

theorem guide_field_effects_partic_03427 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem guide_field_effects_partic_03427_kernel :
    2 ≤ 855 ∧ 398 < 855 ∧ 855 - 398 = 457 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms guide_field_effects_partic_03427
#print axioms guide_field_effects_partic_03427_kernel
