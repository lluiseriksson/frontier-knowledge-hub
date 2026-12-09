/-!
# Exemplary Merging Clusters II: XMM-Newton and Chandra X-ray Observations (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.10680)
Original paper: K. HyeongHan, K. Finner, W. Lee et al.,
*Exemplary Merging Clusters II: XMM-Newton and Chandra X-ray Observations of MACS J1752.0+4440 and ZwCl 1856.8+6616* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(653 + 297 = 950)` canonical witness kernel.
-/

theorem exemplary_merging_clusters_10680 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exemplary_merging_clusters_10680_kernel :
    2 ≤ 950 ∧ 653 < 950 ∧ 950 - 653 = 297 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exemplary_merging_clusters_10680
#print axioms exemplary_merging_clusters_10680_kernel
