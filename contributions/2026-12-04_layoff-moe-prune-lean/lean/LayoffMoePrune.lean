/-!
# Laying-Off-Experts Domain-Conditioned MoE Pruning Dominance (arXiv:2612.01722)
Original paper: Chinmayee Raman, Haolin Yang, Reza Rawassizadeh,
*Laying Off Experts: Domain-Conditioned Pruning of Mixture-of-Experts Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal MoE expert-pruning dominance proving retaining `eKeep < eTot` domain-active experts each of size `1 <= pExp` strictly shrinks total active parameter footprint (`eKeep * pExp < eTot * pExp`):
2. Zero-axiom `[]` `(4, 8, 125)` MoE-pruning kernel.
-/

theorem layoff_moe_param_dom (eKeep eTot pExp : Nat) (he : eKeep < eTot) (hp : 1 ≤ pExp) :
    eKeep * pExp < eTot * pExp := by
  exact Nat.mul_lt_mul_of_pos_right he (by omega)

theorem layoff_moe_kernel : 4 * 125 = 500 ∧ 8 * 125 = 1000 := by
  exact ⟨rfl, rfl⟩

#print axioms layoff_moe_param_dom
#print axioms layoff_moe_kernel
