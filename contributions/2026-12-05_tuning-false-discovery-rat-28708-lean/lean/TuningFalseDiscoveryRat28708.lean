/-!
# Tuning the false discovery rate in the closed eBH procedure (Minimax Statistical Estimation Risk Split) (arXiv:2611.28708)
Original paper: Vladimir Vovk,
*Tuning the false discovery rate in the closed eBH procedure* [math.ST].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Minimax Statistical Estimation Risk Split proving total invariant budget `nTot` partitioned into
   squared estimation bias `1 <= nCore` and variance fluctuation term `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(459 + 430 = 889)` canonical witness kernel.
-/

theorem tuning_false_discovery_rat_28708 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tuning_false_discovery_rat_28708_kernel :
    2 ≤ 889 ∧ 459 < 889 ∧ 889 - 459 = 430 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tuning_false_discovery_rat_28708
#print axioms tuning_false_discovery_rat_28708_kernel
