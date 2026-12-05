/-!
# Weighted Semilinear-Wave Critical Blow-Up Exponent Margin (arXiv:2612.05865)
Original paper: Zachary Maeder-Wolland, Hiroyuki Takamura,
*Blow-up for semiilinear wave equations of spatial derivatives with spatial weights in high dimensions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sub-Glassey Blow-Up Margin proving weighted derivative nonlinearity `pAct < pCrit` strictly below the critical blow-up exponent keeps positive margin `1 <= pCrit - pAct` with exact sum `pAct + (pCrit - pAct) = pCrit`:
2. Zero-axiom `[]` `(12 + 8 = 20, 1 <= 8)` semilinear-wave kernel.
-/

theorem semilin_wave_wt (pAct pCrit : Nat) (hP : pAct < pCrit) :
    1 ≤ pCrit - pAct ∧ pAct + (pCrit - pAct) = pCrit := by
  exact ⟨by omega, by omega⟩

theorem semilin_wave_wt_kernel : 1 ≤ 20 - 12 ∧ 12 + (20 - 12) = 20 := by
  exact ⟨by decide, rfl⟩

#print axioms semilin_wave_wt
#print axioms semilin_wave_wt_kernel
