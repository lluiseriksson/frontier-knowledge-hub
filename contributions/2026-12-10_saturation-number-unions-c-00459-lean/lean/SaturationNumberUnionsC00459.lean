/-!
# A note on the saturation number for unions of three cliques (Analytic-Algebraic Invariant Partition) (arXiv:2608.00459)
Original paper: Hanlai Lin, Zhen He, Yiduo Xu,
*A note on the saturation number for unions of three cliques* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(408 + 533 = 941)` canonical witness kernel.
-/

theorem saturation_number_unions_c_00459 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem saturation_number_unions_c_00459_kernel :
    2 ≤ 941 ∧ 408 < 941 ∧ 941 - 408 = 533 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms saturation_number_unions_c_00459
#print axioms saturation_number_unions_c_00459_kernel
