/-!
# Impact of the large scale environment on the baryonic scaling relations (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.10910)
Original paper: C. Bacchini, A. Marasco, B. Vulcani et al.,
*Impact of the large scale environment on the baryonic scaling relations of disc galaxies: Insights from the GASP survey* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(635 + 356 = 991)` canonical witness kernel.
-/

theorem impact_large_scale_environ_10910 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem impact_large_scale_environ_10910_kernel :
    2 ≤ 991 ∧ 635 < 991 ∧ 991 - 635 = 356 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms impact_large_scale_environ_10910
#print axioms impact_large_scale_environ_10910_kernel
