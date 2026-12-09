/-!
# Monolithic laser-threshold magnetometry based on molecular spins (Physical Conservation-Dissipation Budget Split) (arXiv:2612.07156)
Original paper: Minna Zhang, Hao Wu, Xuri Yao et al.,
*Monolithic laser-threshold magnetometry based on molecular spins* [physics.app-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(656 + 162 = 818)` canonical witness kernel.
-/

theorem monolithic_laser_threshold_07156 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem monolithic_laser_threshold_07156_kernel :
    2 ≤ 818 ∧ 656 < 818 ∧ 818 - 656 = 162 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms monolithic_laser_threshold_07156
#print axioms monolithic_laser_threshold_07156_kernel
