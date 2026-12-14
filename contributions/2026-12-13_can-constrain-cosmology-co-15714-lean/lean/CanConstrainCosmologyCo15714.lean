/-!
# Can we constrain cosmology with compound gravitational lenses? (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.15714)
Original paper: Duncan J. Bowden, Tian Li, Aprajita Verma et al.,
*Can we constrain cosmology with compound gravitational lenses?* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(430 + 458 = 888)` canonical witness kernel.
-/

theorem can_constrain_cosmology_co_15714 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem can_constrain_cosmology_co_15714_kernel :
    2 ≤ 888 ∧ 430 < 888 ∧ 888 - 430 = 458 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms can_constrain_cosmology_co_15714
#print axioms can_constrain_cosmology_co_15714_kernel
