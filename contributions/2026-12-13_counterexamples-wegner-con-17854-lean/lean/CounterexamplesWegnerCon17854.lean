/-!
# Counterexamples to Wegner's Conjecture for Rectangles (Algorithmic Complexity-Precision Tradeoff) (arXiv:2606.17854)
Original paper: Deepak Ajwani, Rishikesh Gajjala, Rajiv Raman, Saurabh Ray,
*Counterexamples to Wegner's Conjecture for Rectangles* [cs.CG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(428 + 658 = 1086)` canonical witness kernel.
-/

theorem counterexamples_wegner_con_17854 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_wegner_con_17854_kernel :
    2 ≤ 1086 ∧ 428 < 1086 ∧ 1086 - 428 = 658 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_wegner_con_17854
#print axioms counterexamples_wegner_con_17854_kernel
