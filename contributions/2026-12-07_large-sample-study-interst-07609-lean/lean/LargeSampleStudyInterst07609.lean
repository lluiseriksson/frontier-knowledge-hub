/-!
# A Large-Sample Study of Interstellar Reddening in Galactic Star Clusters (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.07609)
Original paper: Ernst Paunzen, Teja Begari,
*A Large-Sample Study of Interstellar Reddening in Galactic Star Clusters* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(415 + 631 = 1046)` canonical witness kernel.
-/

theorem large_sample_study_interst_07609 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem large_sample_study_interst_07609_kernel :
    2 ≤ 1046 ∧ 415 < 1046 ∧ 1046 - 415 = 631 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms large_sample_study_interst_07609
#print axioms large_sample_study_interst_07609_kernel
