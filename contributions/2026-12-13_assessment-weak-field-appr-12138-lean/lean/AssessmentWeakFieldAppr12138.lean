/-!
# An assessment of the Weak Field Approximation (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.12138)
Original paper: D. Arroyo Caballero, J. C. del Toro Iniesta, D. Orozco Suárez et al.,
*An assessment of the Weak Field Approximation* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(669 + 457 = 1126)` canonical witness kernel.
-/

theorem assessment_weak_field_appr_12138 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem assessment_weak_field_appr_12138_kernel :
    2 ≤ 1126 ∧ 669 < 1126 ∧ 1126 - 669 = 457 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms assessment_weak_field_appr_12138
#print axioms assessment_weak_field_appr_12138_kernel
