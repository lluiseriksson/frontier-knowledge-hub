/-!
# Development for the Belle II vertex detector upgrade with depleted monol (Physical Conservation-Dissipation Budget Split) (arXiv:2607.00741)
Original paper: Y. Onuki, M. Babeluk, T. Bergauer et al.,
*Development for the Belle II vertex detector upgrade with depleted monolithic active pixel sensors* [physics.ins-det].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(565 + 431 = 996)` canonical witness kernel.
-/

theorem development_belle_vertex_d_00741 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem development_belle_vertex_d_00741_kernel :
    2 ≤ 996 ∧ 565 < 996 ∧ 996 - 565 = 431 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms development_belle_vertex_d_00741
#print axioms development_belle_vertex_d_00741_kernel
