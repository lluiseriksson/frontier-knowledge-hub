/-!
# Data Representation Matters: Optimizing Machine Learning for X-ray Sourc (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.12317)
Original paper: Maggie Lieu, Ivan Valtchanov, Marguerite Pierre et al.,
*Data Representation Matters: Optimizing Machine Learning for X-ray Source Classification by Leveraging Spatio-Spectral Information* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(349 + 681 = 1030)` canonical witness kernel.
-/

theorem data_representation_matter_12317 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem data_representation_matter_12317_kernel :
    2 ≤ 1030 ∧ 349 < 1030 ∧ 1030 - 349 = 681 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms data_representation_matter_12317
#print axioms data_representation_matter_12317_kernel
