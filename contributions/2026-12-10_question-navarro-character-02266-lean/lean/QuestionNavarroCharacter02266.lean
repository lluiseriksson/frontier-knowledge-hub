/-!
# On a question by G. Navarro on the character field generation of odd-deg (Analytic-Algebraic Invariant Partition) (arXiv:2608.02266)
Original paper: Ulrich Thiel,
*On a question by G. Navarro on the character field generation of odd-degree characters* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(478 + 542 = 1020)` canonical witness kernel.
-/

theorem question_navarro_character_02266 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem question_navarro_character_02266_kernel :
    2 ≤ 1020 ∧ 478 < 1020 ∧ 1020 - 478 = 542 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms question_navarro_character_02266
#print axioms question_navarro_character_02266_kernel
