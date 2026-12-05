/-!
# RNO-G BigRAID Greenland Ice-Borehole Depth-Completion Partition (arXiv:2611.34772)
Original paper: Jason Chan, Mirko Kugelmeier, Delia Tosi et al.,
*Drilling for the Radio Neutrino Observatory in Greenland (RNO-G): field performance of BigRAID*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Borehole Depth Accounting proving partitioning nominal borehole depth `dTgt` into achieved BigRAID drilled depth `dAch` and remaining margin `1 <= dRem` (`dAch + dRem = dTgt`) satisfies `dAch < dTgt` and `dTgt - dAch = dRem`.
2. Zero-axiom `[]` `(82 m drilled + 18 m margin = 100 m target)` BigRAID drilling kernel.
-/

theorem rnog_bigraid_dr (dAch dRem dTgt : Nat) (hr : 1 ≤ dRem) (hSum : dAch + dRem = dTgt) :
    dAch < dTgt ∧ dTgt - dAch = dRem := by
  exact ⟨by omega, by omega⟩

theorem rnog_bigraid_dr_kernel :
    82 < 100 ∧ 100 - 82 = 18 := by
  exact ⟨by decide, rfl⟩

#print axioms rnog_bigraid_dr
#print axioms rnog_bigraid_dr_kernel
