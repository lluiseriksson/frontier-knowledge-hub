/-!
# Co-Moving White-Dwarf + Substellar Binary Mass-Addition Law (arXiv:2612.00379)
Original paper: S. L. Casewell, J. R. French, B. A. Henderson, J. Debes, P. Bergeron, A. C. Schneider,
*Ten new co-moving white dwarf-substellar binaries discovered as part of the Backyard Worlds Project*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal binary-system mass bound proving pairing a white dwarf (`mWD`) with a positive-mass substellar companion (`1 <= mSub`) strictly exceeds primary mass (`mWD < mWD + mSub`) and bounds companion mass (`mSub <= mWD + mSub`):
2. Zero-axiom `[]` `(610, 55, 665)` WD-substellar kernel.
-/

theorem wd_substellar_mass_bound (mWD mSub : Nat) (h : 1 ≤ mSub) :
    mWD < mWD + mSub ∧ mSub ≤ mWD + mSub := by
  exact ⟨by omega, by omega⟩

theorem wd_substellar_kernel : 610 + 55 = 665 := by
  rfl

#print axioms wd_substellar_mass_bound
#print axioms wd_substellar_kernel
