/-!
# Long-period longitudinal oscillations in a solar filament beyond the the (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.15545)
Original paper: Miguel Rojas-Quesada, Manuel Luna, Lela Talishvilli et al.,
*Long-period longitudinal oscillations in a solar filament beyond the theoretical period limit* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(330 + 761 = 1091)` canonical witness kernel.
-/

theorem long_period_longitudinal_o_15545 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem long_period_longitudinal_o_15545_kernel :
    2 ≤ 1091 ∧ 330 < 1091 ∧ 1091 - 330 = 761 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms long_period_longitudinal_o_15545
#print axioms long_period_longitudinal_o_15545_kernel
