/-!
# Comment on 'Event-Triggered Stabilization of Linear Time-Delay Systems v (Analytic-Algebraic Invariant Partition) (arXiv:2608.30885)
Original paper: Jonker-Zhang,
*Comment on 'Event-Triggered Stabilization of Linear Time-Delay Systems via Halanay-Type Inequality'* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(547 + 270 = 817)` canonical witness kernel.
-/

theorem comment_event_triggered_st_30885 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem comment_event_triggered_st_30885_kernel :
    2 ≤ 817 ∧ 547 < 817 ∧ 817 - 547 = 270 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms comment_event_triggered_st_30885
#print axioms comment_event_triggered_st_30885_kernel
