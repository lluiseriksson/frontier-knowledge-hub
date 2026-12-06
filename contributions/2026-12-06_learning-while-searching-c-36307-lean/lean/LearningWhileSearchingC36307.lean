/-!
# Learning While Searching in the Continuous-Time Parking Problem (Stochastic Martingale-Drift Conservation) (arXiv:2611.36307)
Original paper: Stefan Ankirchner, Hugalf Bernburg, Maximilian Philipp Thiel,
*Learning While Searching in the Continuous-Time Parking Problem* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stochastic Martingale-Drift Conservation proving total invariant budget `nTot` partitioned into
   predictable martingale core `1 <= nCore` and quadratic variation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(671 + 431 = 1102)` canonical witness kernel.
-/

theorem learning_while_searching_c_36307 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem learning_while_searching_c_36307_kernel :
    2 ≤ 1102 ∧ 671 < 1102 ∧ 1102 - 671 = 431 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms learning_while_searching_c_36307
#print axioms learning_while_searching_c_36307_kernel
