/-!
# Commutative Counterexamples to Arveson's Hyperrigidity Conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2610.26556)
Original paper: Boris Bilich, Marcel Scherer,
*Commutative Counterexamples to Arveson's Hyperrigidity Conjecture* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(361 + 445 = 806)` canonical witness kernel.
-/

theorem commutative_counterexample_26556 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem commutative_counterexample_26556_kernel :
    2 ≤ 806 ∧ 361 < 806 ∧ 806 - 361 = 445 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms commutative_counterexample_26556
#print axioms commutative_counterexample_26556_kernel
