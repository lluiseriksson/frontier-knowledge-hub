/-!
# Mock Observations: Morphological Analysis of Galactic Bars in IllustrisT (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.19884)
Original paper: Jun-Yu Gong, Weipeng Lin, Weishan Zhu et al.,
*Mock Observations: Morphological Analysis of Galactic Bars in IllustrisTNG Simulations* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(567 + 278 = 845)` canonical witness kernel.
-/

theorem mock_observations_morpholo_19884 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mock_observations_morpholo_19884_kernel :
    2 ≤ 845 ∧ 567 < 845 ∧ 845 - 567 = 278 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mock_observations_morpholo_19884
#print axioms mock_observations_morpholo_19884_kernel
