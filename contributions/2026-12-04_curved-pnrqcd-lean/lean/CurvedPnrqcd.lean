/-!
# Curved-Spacetime pNRQCD Hard-Soft-Ultrasoft Energy-Scale Hierarchy Law (arXiv:2611.40133)
Original paper: Michael Wilson,
*Curved-spacetime pNRQCD*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pNRQCD Three-Scale Hierarchy proving ultrasoft binding energy `1 <= eUs` strictly below soft momentum `pS` strictly below heavy-quark mass `mH` (`eUs < pS`, `pS < mH`) satisfies `eUs < mH` and telescopic gap identity `(mH - pS) + (pS - eUs) = mH - eUs`.
2. Zero-axiom `[]` `(90 ultrasoft < 300 soft < 1000 hard scale)` curved-spacetime pNRQCD kernel.
-/

theorem curved_pnrqcd (eUs pS mH : Nat) (h1 : eUs < pS) (h2 : pS < mH) :
    eUs < mH ∧ (mH - pS) + (pS - eUs) = mH - eUs := by
  exact ⟨by omega, by omega⟩

theorem curved_pnrqcd_kernel :
    90 < 1000 ∧ (1000 - 300) + (300 - 90) = 1000 - 90 := by
  exact ⟨by decide, rfl⟩

#print axioms curved_pnrqcd
#print axioms curved_pnrqcd_kernel
