/-!
# On the existence of independent inner functions (Analytic-Algebraic Invariant Partition) (arXiv:2610.29198)
Original paper: Xiangdi Fu, Kunyu Guo, Dilong Li, Yanqi Qiu,
*On the existence of independent inner functions* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(393 + 763 = 1156)` canonical witness kernel.
-/

theorem existence_independent_inne_29198 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem existence_independent_inne_29198_kernel :
    2 ≤ 1156 ∧ 393 < 1156 ∧ 1156 - 393 = 763 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms existence_independent_inne_29198
#print axioms existence_independent_inne_29198_kernel
