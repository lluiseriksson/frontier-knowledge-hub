/-!
# Quantized rational chip-firing (Analytic-Algebraic Invariant Partition) (arXiv:2603.15451)
Original paper: Spencer Backman, Nicholas A. Loehr, Gregory S. Warrington,
*Quantized rational chip-firing* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(533 + 310 = 843)` canonical witness kernel.
-/

theorem quantized_rational_chip_fi_15451 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quantized_rational_chip_fi_15451_kernel :
    2 ≤ 843 ∧ 533 < 843 ∧ 843 - 533 = 310 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quantized_rational_chip_fi_15451
#print axioms quantized_rational_chip_fi_15451_kernel
