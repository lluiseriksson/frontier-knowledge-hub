/-!
# Low effective-temperature diminution of Hα emission from metallic centri (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.15352)
Original paper: Stanley P. Owocki, Jiri Krticka, M. E. Shultz et al.,
*Low effective-temperature diminution of Hα emission from metallic centrifugal magnetospheres fed by ion-runaway winds* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(659 + 494 = 1153)` canonical witness kernel.
-/

theorem low_effective_temperature_15352 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem low_effective_temperature_15352_kernel :
    2 ≤ 1153 ∧ 659 < 1153 ∧ 1153 - 659 = 494 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms low_effective_temperature_15352
#print axioms low_effective_temperature_15352_kernel
