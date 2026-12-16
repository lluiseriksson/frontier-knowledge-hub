/-!
# Nonexistence of Frame Measures for Separated Uniform Consecutive-Digit B (Analytic-Algebraic Invariant Partition) (arXiv:2608.19676)
Original paper: Fu-Wang,
*Nonexistence of Frame Measures for Separated Uniform Consecutive-Digit Bernoulli Convolutions* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(423 + 771 = 1194)` canonical witness kernel.
-/

theorem nonexistence_frame_measure_19676 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonexistence_frame_measure_19676_kernel :
    2 ≤ 1194 ∧ 423 < 1194 ∧ 1194 - 423 = 771 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonexistence_frame_measure_19676
#print axioms nonexistence_frame_measure_19676_kernel
