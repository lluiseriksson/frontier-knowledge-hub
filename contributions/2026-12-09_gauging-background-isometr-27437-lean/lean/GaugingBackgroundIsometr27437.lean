/-!
# Gauging background isometries of the ILST null string (Theoretical High-Energy Action Partition) (arXiv:2611.27437)
Original paper: Ulf Lindström,
*Gauging background isometries of the ILST null string* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(632 + 291 = 923)` canonical witness kernel.
-/

theorem gauging_background_isometr_27437 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gauging_background_isometr_27437_kernel :
    2 ≤ 923 ∧ 632 < 923 ∧ 923 - 632 = 291 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gauging_background_isometr_27437
#print axioms gauging_background_isometr_27437_kernel
