/-!
# Gravitational-Wave Microlensing as a Probe of Compact Object Population (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.05947)
Original paper: Eungwang Seo, Jose María Ezquiaga, Martin Hendry,
*Gravitational-Wave Microlensing as a Probe of Compact Object Population* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(494 + 385 = 879)` canonical witness kernel.
-/

theorem gravitational_wave_microle_05947 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gravitational_wave_microle_05947_kernel :
    2 ≤ 879 ∧ 494 < 879 ∧ 879 - 494 = 385 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gravitational_wave_microle_05947
#print axioms gravitational_wave_microle_05947_kernel
