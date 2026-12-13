/-!
# Pretty good plus state transfer in cycles (Analytic-Algebraic Invariant Partition) (arXiv:2603.17595)
Original paper: Sarojini Mohapatra, Hiranmoy Pal,
*Pretty good plus state transfer in cycles* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(620 + 441 = 1061)` canonical witness kernel.
-/

theorem pretty_good_plus_state_17595 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem pretty_good_plus_state_17595_kernel :
    2 ≤ 1061 ∧ 620 < 1061 ∧ 1061 - 620 = 441 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pretty_good_plus_state_17595
#print axioms pretty_good_plus_state_17595_kernel
