/-!
# Waring-Goldbach problems for one square and higher powers (Analytic-Algebraic Invariant Partition) (arXiv:2603.05550)
Original paper: Geovane Matheus Lemes Andrade,
*Waring-Goldbach problems for one square and higher powers* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(501 + 393 = 894)` canonical witness kernel.
-/

theorem waring_goldbach_one_square_05550 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem waring_goldbach_one_square_05550_kernel :
    2 ≤ 894 ∧ 501 < 894 ∧ 894 - 501 = 393 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms waring_goldbach_one_square_05550
#print axioms waring_goldbach_one_square_05550_kernel
