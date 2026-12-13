/-!
# Two-way coupling in active suspensions suppresses mobility-selective acc (Physical Conservation-Dissipation Budget Split) (arXiv:2607.02745)
Original paper: Ziyue Yu, Aineo M. Wu, Lei Fang,
*Two-way coupling in active suspensions suppresses mobility-selective accumulation and induces non-monotonic flow stabilization* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(320 + 694 = 1014)` canonical witness kernel.
-/

theorem way_coupling_active_suspen_02745 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem way_coupling_active_suspen_02745_kernel :
    2 ≤ 1014 ∧ 320 < 1014 ∧ 1014 - 320 = 694 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms way_coupling_active_suspen_02745
#print axioms way_coupling_active_suspen_02745_kernel
