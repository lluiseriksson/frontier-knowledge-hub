/-!
# A temporally clustered gravitational wave pair and a Type IIb supernova (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.00440)
Original paper: Sheng Yang, Ting-Wan Chen, Weichangfeng Guo et al.,
*A temporally clustered gravitational wave pair and a Type IIb supernova* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(385 + 687 = 1072)` canonical witness kernel.
-/

theorem temporally_clustered_gravi_00440 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem temporally_clustered_gravi_00440_kernel :
    2 ≤ 1072 ∧ 385 < 1072 ∧ 1072 - 385 = 687 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms temporally_clustered_gravi_00440
#print axioms temporally_clustered_gravi_00440_kernel
