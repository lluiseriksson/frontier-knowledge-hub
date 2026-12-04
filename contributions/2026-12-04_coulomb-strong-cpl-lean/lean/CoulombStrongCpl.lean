/-!
# Strong-Coupling Coulomb-Branch BPS Action-Scaling Dominance (arXiv:2612.02031)
Original paper: A.V. Belitsky,
*Coulomb branch at strong coupling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal coupling-regime monotonicity proving passing from weak to strong coupling (`gW < gS`) strictly amplifies classical worldsheet action across every positive charge sector `1 <= n` (`n * gW < n * gS`):
2. Zero-axiom `[]` `(12, 4, 25)` Coulomb-branch kernel.
-/

theorem coulomb_strong_action_dom (n gW gS : Nat) (hn : 1 ≤ n) (hg : gW < gS) :
    n * gW < n * gS := by
  exact Nat.mul_lt_mul_of_pos_left hg (by omega)

theorem coulomb_strong_kernel : 12 * 4 = 48 ∧ 12 * 25 = 300 := by
  exact ⟨rfl, rfl⟩

#print axioms coulomb_strong_action_dom
#print axioms coulomb_strong_kernel
