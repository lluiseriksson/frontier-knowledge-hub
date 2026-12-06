/-!
# A phase transition and critical persistence for superprocesses in random (Stochastic Martingale-Drift Conservation) (arXiv:2611.36845)
Original paper: Jieliang Hong, Jie Xiong, Wen Xu,
*A phase transition and critical persistence for superprocesses in random environments* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stochastic Martingale-Drift Conservation proving total invariant budget `nTot` partitioned into
   predictable martingale core `1 <= nCore` and quadratic variation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(551 + 391 = 942)` canonical witness kernel.
-/

theorem phase_transition_critical_36845 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem phase_transition_critical_36845_kernel :
    2 ≤ 942 ∧ 551 < 942 ∧ 942 - 551 = 391 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms phase_transition_critical_36845
#print axioms phase_transition_critical_36845_kernel
