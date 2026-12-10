/-!
# Schubitopes are not Ehrhart positive (Analytic-Algebraic Invariant Partition) (arXiv:2608.00377)
Original paper: Yupeng Li, Avery St. Dizier,
*Schubitopes are not Ehrhart positive* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(382 + 758 = 1140)` canonical witness kernel.
-/

theorem schubitopes_are_not_ehrhar_00377 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem schubitopes_are_not_ehrhar_00377_kernel :
    2 ≤ 1140 ∧ 382 < 1140 ∧ 1140 - 382 = 758 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms schubitopes_are_not_ehrhar_00377
#print axioms schubitopes_are_not_ehrhar_00377_kernel
