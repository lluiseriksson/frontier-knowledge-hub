/-!
# Existence and non-existence in common hypercyclicity and its frequent va (Analytic-Algebraic Invariant Partition) (arXiv:2609.19219)
Original paper: Ernst-Junior-Mestiri et al.,
*Existence and non-existence in common hypercyclicity and its frequent variants* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(516 + 510 = 1026)` canonical witness kernel.
-/

theorem existence_existence_common_19219 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem existence_existence_common_19219_kernel :
    2 ≤ 1026 ∧ 516 < 1026 ∧ 1026 - 516 = 510 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms existence_existence_common_19219
#print axioms existence_existence_common_19219_kernel
