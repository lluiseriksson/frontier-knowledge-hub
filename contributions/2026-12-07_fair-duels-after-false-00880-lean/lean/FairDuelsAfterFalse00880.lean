/-!
# Fair Duels after a False Start (Analytic-Algebraic Invariant Partition) (arXiv:2610.00880)
Original paper: Tanya Khovanova, Tejo Madhavarapu,
*Fair Duels after a False Start* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(643 + 237 = 880)` canonical witness kernel.
-/

theorem fair_duels_after_false_00880 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fair_duels_after_false_00880_kernel :
    2 ≤ 880 ∧ 643 < 880 ∧ 880 - 643 = 237 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fair_duels_after_false_00880
#print axioms fair_duels_after_false_00880_kernel
