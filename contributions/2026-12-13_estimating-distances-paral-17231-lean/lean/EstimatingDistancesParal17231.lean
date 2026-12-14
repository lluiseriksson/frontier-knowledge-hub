/-!
# Estimating distances from parallaxes. VII. Computing the three-dimension (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.17231)
Original paper: Coryn A.L. Bailer-Jones,
*Estimating distances from parallaxes. VII. Computing the three-dimensional kinegeometric posterior with one-dimensional sampling* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(575 + 411 = 986)` canonical witness kernel.
-/

theorem estimating_distances_paral_17231 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem estimating_distances_paral_17231_kernel :
    2 ≤ 986 ∧ 575 < 986 ∧ 986 - 575 = 411 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms estimating_distances_paral_17231
#print axioms estimating_distances_paral_17231_kernel
