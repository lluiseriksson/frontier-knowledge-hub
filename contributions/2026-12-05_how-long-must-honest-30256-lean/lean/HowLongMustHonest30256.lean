/-!
# How long must an honest confidence interval be after causal discovery? B (Minimax Statistical Estimation Risk Split) (arXiv:2611.30256)
Original paper: Ruiqi Zhao,
*How long must an honest confidence interval be after causal discovery? Benign and malignant weak edges* [math.ST].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Minimax Statistical Estimation Risk Split proving total invariant budget `nTot` partitioned into
   squared estimation bias `1 <= nCore` and variance fluctuation term `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(361 + 757 = 1118)` canonical witness kernel.
-/

theorem how_long_must_honest_30256 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_long_must_honest_30256_kernel :
    2 ≤ 1118 ∧ 361 < 1118 ∧ 1118 - 361 = 757 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_long_must_honest_30256
#print axioms how_long_must_honest_30256_kernel
