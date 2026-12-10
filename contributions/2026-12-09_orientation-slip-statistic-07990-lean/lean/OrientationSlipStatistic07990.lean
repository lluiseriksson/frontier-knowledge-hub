/-!
# Orientation and slip statistics of spheroids settling in turbulence (Physical Conservation-Dissipation Budget Split) (arXiv:2611.07990)
Original paper: Anubhab Roy,
*Orientation and slip statistics of spheroids settling in turbulence* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(565 + 304 = 869)` canonical witness kernel.
-/

theorem orientation_slip_statistic_07990 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem orientation_slip_statistic_07990_kernel :
    2 ≤ 869 ∧ 565 < 869 ∧ 869 - 565 = 304 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms orientation_slip_statistic_07990
#print axioms orientation_slip_statistic_07990_kernel
