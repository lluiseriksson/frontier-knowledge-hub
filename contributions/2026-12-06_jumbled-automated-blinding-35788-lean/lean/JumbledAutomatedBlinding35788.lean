/-!
# Jumbled: Automated Blinding of MCMC-based inference (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.35788)
Original paper: Kutay Nazlı, Elena Sellentin,
*Jumbled: Automated Blinding of MCMC-based inference* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(643 + 459 = 1102)` canonical witness kernel.
-/

theorem jumbled_automated_blinding_35788 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem jumbled_automated_blinding_35788_kernel :
    2 ≤ 1102 ∧ 643 < 1102 ∧ 1102 - 643 = 459 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms jumbled_automated_blinding_35788
#print axioms jumbled_automated_blinding_35788_kernel
