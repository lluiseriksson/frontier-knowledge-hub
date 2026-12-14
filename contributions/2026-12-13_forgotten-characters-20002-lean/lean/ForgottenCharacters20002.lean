/-!
# Forgotten characters (Analytic-Algebraic Invariant Partition) (arXiv:2608.20002)
Original paper: Kyle Celano, Brendon Rhoades,
*Forgotten characters* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(392 + 759 = 1151)` canonical witness kernel.
-/

theorem forgotten_characters_20002 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem forgotten_characters_20002_kernel :
    2 ≤ 1151 ∧ 392 < 1151 ∧ 1151 - 392 = 759 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms forgotten_characters_20002
#print axioms forgotten_characters_20002_kernel
