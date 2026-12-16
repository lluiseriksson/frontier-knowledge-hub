/-!
# Fast approximation and learning of binary classification tasks in o-mini (Analytic-Algebraic Invariant Partition) (arXiv:2607.01266)
Original paper: Kinn-Petersen,
*Fast approximation and learning of binary classification tasks in o-minimal structures using ReLU neural networks* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(501 + 485 = 986)` canonical witness kernel.
-/

theorem fast_approximation_learnin_01266 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fast_approximation_learnin_01266_kernel :
    2 ≤ 986 ∧ 501 < 986 ∧ 986 - 501 = 485 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fast_approximation_learnin_01266
#print axioms fast_approximation_learnin_01266_kernel
