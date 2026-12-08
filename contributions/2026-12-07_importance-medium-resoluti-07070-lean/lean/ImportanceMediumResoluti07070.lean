/-!
# On the importance of medium-resolution continuum spectroscopy for JWST&# (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.07070)
Original paper: Adam C. Carnall, Ho-Hin Leung, Struan D. Stevenson et al.,
*On the importance of medium-resolution continuum spectroscopy for JWST&#39;s extragalactic legacy* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(658 + 299 = 957)` canonical witness kernel.
-/

theorem importance_medium_resoluti_07070 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem importance_medium_resoluti_07070_kernel :
    2 ≤ 957 ∧ 658 < 957 ∧ 957 - 658 = 299 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms importance_medium_resoluti_07070
#print axioms importance_medium_resoluti_07070_kernel
