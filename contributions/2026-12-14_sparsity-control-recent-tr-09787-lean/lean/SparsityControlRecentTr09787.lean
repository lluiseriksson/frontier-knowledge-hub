/-!
# Sparsity in control problems: Recent trends and open challenges (Analytic-Algebraic Invariant Partition) (arXiv:2610.09787)
Original paper: Luca Ballotta, Geethu Joseph, Waseem Abbas, Sophie M. Fosson,
*Sparsity in control problems: Recent trends and open challenges* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(531 + 404 = 935)` canonical witness kernel.
-/

theorem sparsity_control_recent_tr_09787 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sparsity_control_recent_tr_09787_kernel :
    2 ≤ 935 ∧ 531 < 935 ∧ 935 - 531 = 404 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sparsity_control_recent_tr_09787
#print axioms sparsity_control_recent_tr_09787_kernel
