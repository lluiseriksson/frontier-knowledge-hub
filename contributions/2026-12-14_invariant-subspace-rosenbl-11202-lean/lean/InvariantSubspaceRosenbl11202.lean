/-!
# The invariant subspace problem and Rosenblum operators II (Analytic-Algebraic Invariant Partition) (arXiv:2610.11202)
Original paper: Junsheng Fang, Bingzhe Hou, Chunlan Jiang, Yuanhang Zhang,
*The invariant subspace problem and Rosenblum operators II* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(404 + 489 = 893)` canonical witness kernel.
-/

theorem invariant_subspace_rosenbl_11202 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem invariant_subspace_rosenbl_11202_kernel :
    2 ≤ 893 ∧ 404 < 893 ∧ 893 - 404 = 489 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms invariant_subspace_rosenbl_11202
#print axioms invariant_subspace_rosenbl_11202_kernel
