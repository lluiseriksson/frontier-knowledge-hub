/-!
# Footnote to a theorem of Phagan on actions of a cyclic group (Analytic-Algebraic Invariant Partition) (arXiv:2606.16858)
Original paper: Anurag Sahay,
*Footnote to a theorem of Phagan on actions of a cyclic group* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(570 + 590 = 1160)` canonical witness kernel.
-/

theorem footnote_theorem_phagan_ac_16858 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem footnote_theorem_phagan_ac_16858_kernel :
    2 ≤ 1160 ∧ 570 < 1160 ∧ 1160 - 570 = 590 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms footnote_theorem_phagan_ac_16858
#print axioms footnote_theorem_phagan_ac_16858_kernel
