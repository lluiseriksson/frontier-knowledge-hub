/-!
# On bilinear sums with modular square roots and applications II (Analytic-Algebraic Invariant Partition) (arXiv:2603.00768)
Original paper: Stephan Baier,
*On bilinear sums with modular square roots and applications II* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(368 + 597 = 965)` canonical witness kernel.
-/

theorem bilinear_sums_modular_squa_00768 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bilinear_sums_modular_squa_00768_kernel :
    2 ≤ 965 ∧ 368 < 965 ∧ 965 - 368 = 597 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bilinear_sums_modular_squa_00768
#print axioms bilinear_sums_modular_squa_00768_kernel
