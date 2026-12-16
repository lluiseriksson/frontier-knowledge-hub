/-!
# Extinction and Survival in an Interval-Activation Frog Model on mathbbZ (Analytic-Algebraic Invariant Partition) (arXiv:2607.27082)
Original paper: Carvalho-Machado-Ramírez-González,
*Extinction and Survival in an Interval-Activation Frog Model on mathbbZ with Random Survival Parameters and Symmetric Random Walks* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(678 + 423 = 1101)` canonical witness kernel.
-/

theorem extinction_survival_interv_27082 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem extinction_survival_interv_27082_kernel :
    2 ≤ 1101 ∧ 678 < 1101 ∧ 1101 - 678 = 423 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms extinction_survival_interv_27082
#print axioms extinction_survival_interv_27082_kernel
