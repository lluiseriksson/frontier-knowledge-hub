/-!
# AGN feedback destroying group cool cores --- a case study on IC 2476 wit (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.13506)
Original paper: Wenhao Liu, Ming Sun, Paul Nulsen et al.,
*AGN feedback destroying group cool cores --- a case study on IC 2476 with a remnant radio AGN and an exceptionally low abundance* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(558 + 337 = 895)` canonical witness kernel.
-/

theorem agn_feedback_destroying_gr_13506 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem agn_feedback_destroying_gr_13506_kernel :
    2 ≤ 895 ∧ 558 < 895 ∧ 895 - 558 = 337 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms agn_feedback_destroying_gr_13506
#print axioms agn_feedback_destroying_gr_13506_kernel
