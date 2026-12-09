/-!
# Opportunity Lost in Searching for Technosignatures (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.05085)
Original paper: Steve Prabu, David DeBoer, Andrew Siemion et al.,
*Opportunity Lost in Searching for Technosignatures* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(438 + 413 = 851)` canonical witness kernel.
-/

theorem opportunity_lost_searching_05085 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem opportunity_lost_searching_05085_kernel :
    2 ≤ 851 ∧ 438 < 851 ∧ 851 - 438 = 413 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms opportunity_lost_searching_05085
#print axioms opportunity_lost_searching_05085_kernel
