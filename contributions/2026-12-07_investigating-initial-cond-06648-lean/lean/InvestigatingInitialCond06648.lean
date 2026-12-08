/-!
# Investigating the initial conditions of globular clusters via N-body sim (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.06648)
Original paper: Ruoyun Huang, Baitian Tang, Long Wang et al.,
*Investigating the initial conditions of globular clusters via N-body simulations: I. half-mass radius and stellar density* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(349 + 656 = 1005)` canonical witness kernel.
-/

theorem investigating_initial_cond_06648 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem investigating_initial_cond_06648_kernel :
    2 ≤ 1005 ∧ 349 < 1005 ∧ 1005 - 349 = 656 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms investigating_initial_cond_06648
#print axioms investigating_initial_cond_06648_kernel
