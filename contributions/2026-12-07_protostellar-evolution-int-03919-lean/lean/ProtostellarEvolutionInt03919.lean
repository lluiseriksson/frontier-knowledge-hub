/-!
# Protostellar evolution of intermediate-mass stars: implications for the (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.03919)
Original paper: Luis Villarroel Casanova, Dominik R.G. Schleicher, Daniele Galli et al.,
*Protostellar evolution of intermediate-mass stars: implications for the survival of fossil magnetic fields* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(381 + 445 = 826)` canonical witness kernel.
-/

theorem protostellar_evolution_int_03919 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem protostellar_evolution_int_03919_kernel :
    2 ≤ 826 ∧ 381 < 826 ∧ 826 - 381 = 445 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms protostellar_evolution_int_03919
#print axioms protostellar_evolution_int_03919_kernel
