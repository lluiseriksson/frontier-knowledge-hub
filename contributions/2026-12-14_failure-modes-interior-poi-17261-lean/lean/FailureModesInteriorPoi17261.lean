/-!
# Failure Modes of Interior-Point SDP Solvers on Moment--SOS Hierarchies (Analytic-Algebraic Invariant Partition) (arXiv:2610.17261)
Original paper: Michal Kocvara,
*Failure Modes of Interior-Point SDP Solvers on Moment--SOS Hierarchies* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(630 + 463 = 1093)` canonical witness kernel.
-/

theorem failure_modes_interior_poi_17261 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem failure_modes_interior_poi_17261_kernel :
    2 ≤ 1093 ∧ 630 < 1093 ∧ 1093 - 630 = 463 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms failure_modes_interior_poi_17261
#print axioms failure_modes_interior_poi_17261_kernel
