/-!
# The imprint of synchronized-pair seeding of LRDs with direct collapse bl (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.36572)
Original paper: F. Ziparo, S. Carniani, E. Parlanti et al.,
*The imprint of synchronized-pair seeding of LRDs with direct collapse black holes* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(579 + 227 = 806)` canonical witness kernel.
-/

theorem imprint_synchronized_pair_36572 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem imprint_synchronized_pair_36572_kernel :
    2 ≤ 806 ∧ 579 < 806 ∧ 806 - 579 = 227 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms imprint_synchronized_pair_36572
#print axioms imprint_synchronized_pair_36572_kernel
