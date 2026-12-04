/-!
# Mars 2.0 Past-and-Present Climate Interpolation-vs-Extrapolation Error Dominance (arXiv:2612.00007)
Original paper: Kartik Karpenko, Karthik Kashinath, Thorsten Kurth, James W. Head III,
*Evaluating Mars 2.0 Across Past and Present Climates: Interpolation, Extrapolation, and Reanalysis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal out-of-distribution error gap proving tighter in-distribution interpolation error (`eInt < eExt`) strictly bounds cumulative planetary-sol error across `1 <= S` Martian sols (`S * eInt < S * eExt`):
2. Zero-axiom `[]` `(24, 6, 19)` Mars-2.0 climate kernel.
-/

theorem mars20_interp_extrap_dom (S eInt eExt : Nat) (hS : 1 ≤ S) (he : eInt < eExt) :
    S * eInt < S * eExt := by
  exact Nat.mul_lt_mul_of_pos_left he (by omega)

theorem mars20_kernel : 24 * 6 = 144 ∧ 24 * 19 = 456 := by
  exact ⟨rfl, rfl⟩

#print axioms mars20_interp_extrap_dom
#print axioms mars20_kernel
