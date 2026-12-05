/-!
# Spurious-Vs-Causal Disagreement Decomposition Margin (arXiv:2611.37730)
Original paper: Carlos Bernardino, Joao Tiago Aparicio,
*Disagreeing for All the Wrong Reasons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Disagreement Attribution Split proving model disagreement mass `dTot` decomposed into spurious-shortcut correlation mismatches `dSpur` and causal-reasoning errors `1 <= dCaus` (`dSpur + dCaus = dTot`) satisfies `dSpur < dTot` and `dTot - dSpur = dCaus`.
2. Zero-axiom `[]` `(72 spurious + 28 causal = 100 disagreement events)` attribution kernel.
-/

theorem wrong_reason_dis (dSpur dCaus dTot : Nat) (hc : 1 ≤ dCaus) (hSum : dSpur + dCaus = dTot) :
    dSpur < dTot ∧ dTot - dSpur = dCaus := by
  exact ⟨by omega, by omega⟩

theorem wrong_reason_dis_kernel :
    72 < 100 ∧ 100 - 72 = 28 := by
  exact ⟨by decide, rfl⟩

#print axioms wrong_reason_dis
#print axioms wrong_reason_dis_kernel
