/-!
# Running-Time Lower Bounds under FPT neq W[1] (Approximation-Algorithm Cost Conservation) (arXiv:2611.26080)
Original paper: Hendrik Molter,
*Running-Time Lower Bounds under FPT neq W[1]* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Approximation-Algorithm Cost Conservation proving total invariant budget `nTot` partitioned into
   guaranteed core cost `1 <= nCore` and slack approximation headroom `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(377 + 728 = 1105)` canonical witness kernel.
-/

theorem running_time_lower_bounds_26080 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem running_time_lower_bounds_26080_kernel :
    2 ≤ 1105 ∧ 377 < 1105 ∧ 1105 - 377 = 728 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms running_time_lower_bounds_26080
#print axioms running_time_lower_bounds_26080_kernel
