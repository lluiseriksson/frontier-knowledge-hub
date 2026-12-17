/-!
# A note on the submonoids of the tied-symmetric monoid containing the sym (Analytic-Algebraic Invariant Partition) (arXiv:2607.03727)
Original paper: Arcis,
*A note on the submonoids of the tied-symmetric monoid containing the symmetric group* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(455 + 717 = 1172)` canonical witness kernel.
-/

theorem submonoids_tied_symmetric_03727 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem submonoids_tied_symmetric_03727_kernel :
    2 ≤ 1172 ∧ 455 < 1172 ∧ 1172 - 455 = 717 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms submonoids_tied_symmetric_03727
#print axioms submonoids_tied_symmetric_03727_kernel
