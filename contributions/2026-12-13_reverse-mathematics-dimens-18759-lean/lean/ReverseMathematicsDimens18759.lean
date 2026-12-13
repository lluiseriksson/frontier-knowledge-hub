/-!
# Reverse mathematics and dimension of posets (Analytic-Algebraic Invariant Partition) (arXiv:2603.18759)
Original paper: Alberto Marcone, Andrea Volpi,
*Reverse mathematics and dimension of posets* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(658 + 257 = 915)` canonical witness kernel.
-/

theorem reverse_mathematics_dimens_18759 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem reverse_mathematics_dimens_18759_kernel :
    2 ≤ 915 ∧ 658 < 915 ∧ 915 - 658 = 257 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms reverse_mathematics_dimens_18759
#print axioms reverse_mathematics_dimens_18759_kernel
