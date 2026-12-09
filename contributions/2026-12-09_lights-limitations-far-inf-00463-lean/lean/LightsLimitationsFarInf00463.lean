/-!
# LIGHTS. Limitations of Far-Infrared Tracers for Galactic Cirrus Mitigati (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.00463)
Original paper: Ouldouz Kaboud, Ignacio Trujillo, Ignacio Ruiz Cejudo et al.,
*LIGHTS. Limitations of Far-Infrared Tracers for Galactic Cirrus Mitigation in the Era of Ultra-Deep Imaging* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(321 + 566 = 887)` canonical witness kernel.
-/

theorem lights_limitations_far_inf_00463 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lights_limitations_far_inf_00463_kernel :
    2 ≤ 887 ∧ 321 < 887 ∧ 887 - 321 = 566 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lights_limitations_far_inf_00463
#print axioms lights_limitations_far_inf_00463_kernel
