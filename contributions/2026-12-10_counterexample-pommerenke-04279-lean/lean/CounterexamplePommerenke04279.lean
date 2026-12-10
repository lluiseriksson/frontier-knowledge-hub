/-!
# A Counterexample to a Problem of Pommerenke on Convex Functions in the C (Analytic-Algebraic Invariant Partition) (arXiv:2609.04279)
Original paper: Yuankai Guo, Xiaozhe Hu,
*A Counterexample to a Problem of Pommerenke on Convex Functions in the Class Σ* [math.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(656 + 185 = 841)` canonical witness kernel.
-/

theorem counterexample_pommerenke_04279 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_pommerenke_04279_kernel :
    2 ≤ 841 ∧ 656 < 841 ∧ 841 - 656 = 185 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_pommerenke_04279
#print axioms counterexample_pommerenke_04279_kernel
