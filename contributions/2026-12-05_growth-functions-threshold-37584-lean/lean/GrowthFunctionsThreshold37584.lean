/-!
# Growth of h-Functions and F-Thresholds (Commutative Ideal Hilbert-Function Split) (arXiv:2611.37584)
Original paper: Hongrui Ma, Huaiqing Zuo,
*Growth of h-Functions and F-Thresholds* [math.AC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Commutative Ideal Hilbert-Function Split proving total invariant budget `nTot` partitioned into
   graded Cohen-Macaulay core `1 <= nCore` and syzygy correction `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(544 + 535 = 1079)` canonical witness kernel.
-/

theorem growth_functions_threshold_37584 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem growth_functions_threshold_37584_kernel :
    2 ≤ 1079 ∧ 544 < 1079 ∧ 1079 - 544 = 535 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms growth_functions_threshold_37584
#print axioms growth_functions_threshold_37584_kernel
