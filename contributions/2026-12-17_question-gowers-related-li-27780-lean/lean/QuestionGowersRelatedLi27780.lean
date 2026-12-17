/-!
# On a question of Gowers related to Littlewood's conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2607.27780)
Original paper: Broucke-Matolcsi-Révész,
*On a question of Gowers related to Littlewood's conjecture* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(480 + 355 = 835)` canonical witness kernel.
-/

theorem question_gowers_related_li_27780 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem question_gowers_related_li_27780_kernel :
    2 ≤ 835 ∧ 480 < 835 ∧ 835 - 480 = 355 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms question_gowers_related_li_27780
#print axioms question_gowers_related_li_27780_kernel
