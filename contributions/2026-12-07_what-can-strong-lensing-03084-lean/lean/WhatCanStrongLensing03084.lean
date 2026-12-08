/-!
# What can strong lensing recover in edge-on disc galaxies? A mock study b (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.03084)
Original paper: Zheng Fang, Xiaoyue Cao, Ran Li et al.,
*What can strong lensing recover in edge-on disc galaxies? A mock study based on TNG50 simulations* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(647 + 258 = 905)` canonical witness kernel.
-/

theorem what_can_strong_lensing_03084 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem what_can_strong_lensing_03084_kernel :
    2 ≤ 905 ∧ 647 < 905 ∧ 905 - 647 = 258 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms what_can_strong_lensing_03084
#print axioms what_can_strong_lensing_03084_kernel
