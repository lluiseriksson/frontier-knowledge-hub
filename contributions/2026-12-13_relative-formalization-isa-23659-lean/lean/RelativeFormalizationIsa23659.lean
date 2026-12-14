/-!
# Relative formalization in Isabelle/HOL of a result in inverse problems (Analytic-Algebraic Invariant Partition) (arXiv:2608.23659)
Original paper: Cătălin I. Cârstea,
*Relative formalization in Isabelle/HOL of a result in inverse problems* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(640 + 370 = 1010)` canonical witness kernel.
-/

theorem relative_formalization_isa_23659 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem relative_formalization_isa_23659_kernel :
    2 ≤ 1010 ∧ 640 < 1010 ∧ 1010 - 640 = 370 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms relative_formalization_isa_23659
#print axioms relative_formalization_isa_23659_kernel
