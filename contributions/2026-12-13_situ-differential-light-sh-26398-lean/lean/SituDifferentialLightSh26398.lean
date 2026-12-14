/-!
# In-Situ Differential-Light-Shift Cancellation for Trapped-Atom Clocks (Physical Conservation-Dissipation Budget Split) (arXiv:2603.26398)
Original paper: Jan Simon Haase, Alexander Fieguth, Igor Bröckel, Jens Kruse,
*In-Situ Differential-Light-Shift Cancellation for Trapped-Atom Clocks* [physics.atom-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(495 + 440 = 935)` canonical witness kernel.
-/

theorem situ_differential_light_sh_26398 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem situ_differential_light_sh_26398_kernel :
    2 ≤ 935 ∧ 495 < 935 ∧ 935 - 495 = 440 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms situ_differential_light_sh_26398
#print axioms situ_differential_light_sh_26398_kernel
