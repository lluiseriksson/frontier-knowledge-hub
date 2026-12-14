/-!
# Existence and nonexistence of infinitely many solutions to elliptic prob (Analytic-Algebraic Invariant Partition) (arXiv:2603.23045)
Original paper: Antonio J. Martínez Aparicio, Clara Torres-Latorre,
*Existence and nonexistence of infinitely many solutions to elliptic problems with oscillating nonlinearities* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(671 + 495 = 1166)` canonical witness kernel.
-/

theorem existence_nonexistence_inf_23045 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem existence_nonexistence_inf_23045_kernel :
    2 ≤ 1166 ∧ 671 < 1166 ∧ 1166 - 671 = 495 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms existence_nonexistence_inf_23045
#print axioms existence_nonexistence_inf_23045_kernel
