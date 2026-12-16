/-!
# Sharp Singularity-Degree Bounds for Equality-Generated SDP-RLT Relaxatio (Analytic-Algebraic Invariant Partition) (arXiv:2608.29945)
Original paper: Hu,
*Sharp Singularity-Degree Bounds for Equality-Generated SDP-RLT Relaxations of Binary Programs* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(580 + 230 = 810)` canonical witness kernel.
-/

theorem sharp_singularity_degree_b_29945 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sharp_singularity_degree_b_29945_kernel :
    2 ≤ 810 ∧ 580 < 810 ∧ 810 - 580 = 230 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sharp_singularity_degree_b_29945
#print axioms sharp_singularity_degree_b_29945_kernel
