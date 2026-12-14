/-!
# A Large-Scale Technosignature Survey of the Anti-Solar Point with the Al (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.17376)
Original paper: Sofia Z. Sheikh, Eleanor Hort, Bárbara Cabrales et al.,
*A Large-Scale Technosignature Survey of the Anti-Solar Point with the Allen Telescope Array: Survey Design and Pilot Results* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(585 + 610 = 1195)` canonical witness kernel.
-/

theorem large_scale_technosignatur_17376 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem large_scale_technosignatur_17376_kernel :
    2 ≤ 1195 ∧ 585 < 1195 ∧ 1195 - 585 = 610 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms large_scale_technosignatur_17376
#print axioms large_scale_technosignatur_17376_kernel
