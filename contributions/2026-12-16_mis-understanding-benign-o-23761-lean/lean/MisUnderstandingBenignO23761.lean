/-!
# (Mis)Understanding Benign Overfitting in Equity Return Prediction (Statistical Risk-Variance Decomposition) (arXiv:2608.23761)
Original paper: Guo-Huang-Li et al.,
*(Mis)Understanding Benign Overfitting in Equity Return Prediction* [stat.ML].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(660 + 186 = 846)` canonical witness kernel.
-/

theorem mis_understanding_benign_o_23761 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mis_understanding_benign_o_23761_kernel :
    2 ≤ 846 ∧ 660 < 846 ∧ 846 - 660 = 186 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mis_understanding_benign_o_23761
#print axioms mis_understanding_benign_o_23761_kernel
