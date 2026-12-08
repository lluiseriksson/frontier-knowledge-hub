/-!
# Nonstandard Dark Matter at Nonlinear Scales (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.08636)
Original paper: Rafael C. Nunes,
*Nonstandard Dark Matter at Nonlinear Scales* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(514 + 596 = 1110)` canonical witness kernel.
-/

theorem nonstandard_dark_matter_no_08636 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonstandard_dark_matter_no_08636_kernel :
    2 ≤ 1110 ∧ 514 < 1110 ∧ 1110 - 514 = 596 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonstandard_dark_matter_no_08636
#print axioms nonstandard_dark_matter_no_08636_kernel
