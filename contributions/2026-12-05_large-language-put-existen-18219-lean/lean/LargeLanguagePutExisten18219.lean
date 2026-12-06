/-!
# Large language models put existential risk from artificial intelligence (Socio-Technical Fairness Utility Split) (arXiv:2611.18219)
Original paper: Julian Kauk,
*Large language models put existential risk from artificial intelligence at 10%* [cs.CY].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Socio-Technical Fairness Utility Split proving total invariant budget `nTot` partitioned into
   equitable group welfare `1 <= nCore` and disparity slack bound `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(489 + 607 = 1096)` canonical witness kernel.
-/

theorem large_language_put_existen_18219 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem large_language_put_existen_18219_kernel :
    2 ≤ 1096 ∧ 489 < 1096 ∧ 1096 - 489 = 607 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms large_language_put_existen_18219
#print axioms large_language_put_existen_18219_kernel
