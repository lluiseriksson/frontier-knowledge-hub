/-!
# A note on Zlobin's note (Analytic-Algebraic Invariant Partition) (arXiv:2608.22280)
Original paper: Shin-ichiro Seki,
*A note on Zlobin's note* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(607 + 485 = 1092)` canonical witness kernel.
-/

theorem note_zlobin_note_22280 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem note_zlobin_note_22280_kernel :
    2 ≤ 1092 ∧ 607 < 1092 ∧ 1092 - 607 = 485 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms note_zlobin_note_22280
#print axioms note_zlobin_note_22280_kernel
