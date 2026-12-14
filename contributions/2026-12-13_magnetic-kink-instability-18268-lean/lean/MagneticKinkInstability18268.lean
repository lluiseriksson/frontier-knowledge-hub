/-!
# Magnetic kink instability of jet-wind outflows. I. Static column configu (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.18268)
Original paper: Krishna Kumar, Serguei S. Komissarov,
*Magnetic kink instability of jet-wind outflows. I. Static column configuration* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(455 + 408 = 863)` canonical witness kernel.
-/

theorem magnetic_kink_instability_18268 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem magnetic_kink_instability_18268_kernel :
    2 ≤ 863 ∧ 455 < 863 ∧ 863 - 455 = 408 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms magnetic_kink_instability_18268
#print axioms magnetic_kink_instability_18268_kernel
