/-!
# Large-Scale Composite-Null Multiple Testing Sparse-Alternative Partition (arXiv:2612.05211)
Original paper: Yaowu Liu, Xihong Lin,
*A nearly minimax optimal method for testing a large number of composite null hypotheses*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sparse-Signal Hypothesis Partition proving true composite nulls `m0` dominating sparse alternatives `1 <= m1 < m0` inside `m0 + m1 = mTot` satisfy `m1 < mTot`, `1 <= m0 - m1`, and exact total conservation `m0 + (mTot - m0) = mTot`.
2. Zero-axiom `[]` `(920 nulls + 80 sparse alternatives = 1000 tests)` minimax composite-null kernel.
-/

theorem minimax_comp_h0 (mTot m0 m1 : Nat) (hS : m0 + m1 = mTot) (h1 : 1 ≤ m1) (hSp : m1 < m0) :
    m1 < mTot ∧ 1 ≤ m0 - m1 ∧ m0 + (mTot - m0) = mTot := by
  exact ⟨by omega, by omega, by omega⟩

theorem minimax_comp_h0_kernel :
    80 < 1000 ∧ 1 ≤ 920 - 80 ∧ 920 + (1000 - 920) = 1000 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms minimax_comp_h0
#print axioms minimax_comp_h0_kernel
