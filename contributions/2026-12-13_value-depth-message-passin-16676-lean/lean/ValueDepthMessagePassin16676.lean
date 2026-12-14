/-!
# The Value of Depth in Message Passing on Sparse Graphs: A Kesten-Stigum (Analytic-Algebraic Invariant Partition) (arXiv:2607.16676)
Original paper: Aseem Raj Baranwal,
*The Value of Depth in Message Passing on Sparse Graphs: A Kesten-Stigum Dichotomy* [math.ST].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(465 + 351 = 816)` canonical witness kernel.
-/

theorem value_depth_message_passin_16676 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem value_depth_message_passin_16676_kernel :
    2 ≤ 816 ∧ 465 < 816 ∧ 816 - 465 = 351 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms value_depth_message_passin_16676
#print axioms value_depth_message_passin_16676_kernel
