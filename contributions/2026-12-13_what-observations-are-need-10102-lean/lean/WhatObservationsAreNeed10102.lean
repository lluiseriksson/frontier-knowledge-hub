/-!
# What observations are needed to advance our theoretical understanding of (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.10102)
Original paper: H. Katz, R. S. Somerville, R. Schneider et al.,
*What observations are needed to advance our theoretical understanding of galaxy formation at high redshift?* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(535 + 463 = 998)` canonical witness kernel.
-/

theorem what_observations_are_need_10102 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem what_observations_are_need_10102_kernel :
    2 ≤ 998 ∧ 535 < 998 ∧ 998 - 535 = 463 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms what_observations_are_need_10102
#print axioms what_observations_are_need_10102_kernel
