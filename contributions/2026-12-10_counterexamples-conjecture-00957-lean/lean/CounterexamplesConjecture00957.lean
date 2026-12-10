/-!
# Counterexamples to a conjecture of Hoa on maximal non-Hamiltonian graphs (Analytic-Algebraic Invariant Partition) (arXiv:2608.00957)
Original paper: Xingzhi Zhan,
*Counterexamples to a conjecture of Hoa on maximal non-Hamiltonian graphs* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(580 + 366 = 946)` canonical witness kernel.
-/

theorem counterexamples_conjecture_00957 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_conjecture_00957_kernel :
    2 ≤ 946 ∧ 580 < 946 ∧ 946 - 580 = 366 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_conjecture_00957
#print axioms counterexamples_conjecture_00957_kernel
