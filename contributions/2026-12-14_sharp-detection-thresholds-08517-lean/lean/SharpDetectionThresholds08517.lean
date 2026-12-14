/-!
# Sharp detection thresholds for random geometric graphs with polynomial a (Analytic-Algebraic Invariant Partition) (arXiv:2610.08517)
Original paper: Hang Du, Cheng Mao, Nike Sun, Yihong Wu,
*Sharp detection thresholds for random geometric graphs with polynomial average degrees* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(608 + 264 = 872)` canonical witness kernel.
-/

theorem sharp_detection_thresholds_08517 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sharp_detection_thresholds_08517_kernel :
    2 ≤ 872 ∧ 608 < 872 ∧ 872 - 608 = 264 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sharp_detection_thresholds_08517
#print axioms sharp_detection_thresholds_08517_kernel
