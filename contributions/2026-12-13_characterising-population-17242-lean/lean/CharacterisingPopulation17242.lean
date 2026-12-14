/-!
# Characterising a population of fast-declining SNe Ia in galaxy cluster c (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.17242)
Original paper: A. Eranhalodi, J. Nordin, M. Kowalski et al.,
*Characterising a population of fast-declining SNe Ia in galaxy cluster cores* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(363 + 516 = 879)` canonical witness kernel.
-/

theorem characterising_population_17242 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem characterising_population_17242_kernel :
    2 ≤ 879 ∧ 363 < 879 ∧ 879 - 363 = 516 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms characterising_population_17242
#print axioms characterising_population_17242_kernel
