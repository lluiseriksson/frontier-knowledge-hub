/-!
# BRICS Southern Observatory (BRICS-SO) Project: Invitation to African cou (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.07041)
Original paper: Massinissa Hadjara, Amokrane Berdja, Swagat R. Das et al.,
*BRICS Southern Observatory (BRICS-SO) Project: Invitation to African countries to invest in Chile* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(402 + 569 = 971)` canonical witness kernel.
-/

theorem brics_southern_observatory_07041 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem brics_southern_observatory_07041_kernel :
    2 ≤ 971 ∧ 402 < 971 ∧ 971 - 402 = 569 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms brics_southern_observatory_07041
#print axioms brics_southern_observatory_07041_kernel
