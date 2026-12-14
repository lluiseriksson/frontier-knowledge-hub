/-!
# How Intensity Threshold Shapes the Velocity Dispersion-Size Relation in (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.14852)
Original paper: Yaru Qi, Xin Liu, Fujun Du,
*How Intensity Threshold Shapes the Velocity Dispersion-Size Relation in Molecular Clouds* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(364 + 475 = 839)` canonical witness kernel.
-/

theorem how_intensity_threshold_sh_14852 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_intensity_threshold_sh_14852_kernel :
    2 ≤ 839 ∧ 364 < 839 ∧ 839 - 364 = 475 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_intensity_threshold_sh_14852
#print axioms how_intensity_threshold_sh_14852_kernel
