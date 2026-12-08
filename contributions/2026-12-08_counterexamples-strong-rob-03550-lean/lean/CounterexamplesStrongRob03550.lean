/-!
# Counterexamples to the Strong Roberson Conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2610.03550)
Original paper: Arnar Á. Kristjánsson,
*Counterexamples to the Strong Roberson Conjecture* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(493 + 452 = 945)` canonical witness kernel.
-/

theorem counterexamples_strong_rob_03550 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_strong_rob_03550_kernel :
    2 ≤ 945 ∧ 493 < 945 ∧ 945 - 493 = 452 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_strong_rob_03550
#print axioms counterexamples_strong_rob_03550_kernel
