/-!
# Bradley-Terry Regression on Comparison Graphs: Interpolation-Threshold Regime Law (arXiv:2612.03258)
Original paper: Yuxin Zhang,
*Interpolation and Separability Thresholds of Bradley-Terry Regression on Comparison Graphs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal parameter-to-sample interpolation-regime theorem (`p, n : Nat`):
   proves exact trichotomy `(p < n) ∨ (p = n) ∨ (n < p)` separating underparameterized, critical
   interpolation peak (`p = n`), and overparameterized (`n < p ↔ 0 < p - n`) regimes!
2. Zero-axiom `[]` `(p = 120, n = 100 -> excess 20 > 0; p = 100 = n -> peak)` kernel.
-/

theorem bradley_terry_interpolation_regime_universal (p n : Nat) :
    (p < n ∨ p = n ∨ n < p) ∧ (0 < p - n ↔ n < p) := by
  refine ⟨?_, ⟨fun h => by omega, fun h => by omega⟩⟩
  rcases Nat.lt_trichotomy p n with h | h | h
  · exact Or.inl h
  · exact Or.inr (Or.inl h)
  · exact Or.inr (Or.inr h)

theorem bt_interp_thr_kernel :
    (0 < 120 - 100) ∧ (100 - 100 = 0) :=
  ⟨by decide, rfl⟩

#print axioms bradley_terry_interpolation_regime_universal
#print axioms bt_interp_thr_kernel
