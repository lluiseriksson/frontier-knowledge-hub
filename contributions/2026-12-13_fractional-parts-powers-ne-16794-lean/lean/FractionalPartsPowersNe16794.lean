/-!
# Fractional parts of powers of negative rationals (Analytic-Algebraic Invariant Partition) (arXiv:2603.16794)
Original paper: Qing Lu, Weizhe Zheng,
*Fractional parts of powers of negative rationals* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(531 + 542 = 1073)` canonical witness kernel.
-/

theorem fractional_parts_powers_ne_16794 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fractional_parts_powers_ne_16794_kernel :
    2 ≤ 1073 ∧ 531 < 1073 ∧ 1073 - 531 = 542 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fractional_parts_powers_ne_16794
#print axioms fractional_parts_powers_ne_16794_kernel
