/-!
# Router-Free MoE Competition Hindsight Oracle Loss Dominance (arXiv:2612.03136)
Original paper: So Kariyama, Masanori Koyama,
*Specialization Before Routing: Router-Free Competition Unlocks High Hindsight Performance in Mixture-of-Experts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal competitive hindsight bound proving selecting the winning specialized expert (`min l1 l2`) achieves loss no worse than either individual expert (`min l1 l2 <= l1 /\ min l1 l2 <= l2`):
2. Zero-axiom `[]` `(17, 29)` MoE competition kernel.
-/

theorem spec_bef_rout_oracle_bound (l1 l2 : Nat) :
    min l1 l2 ≤ l1 ∧ min l1 l2 ≤ l2 := by
  exact ⟨by omega, by omega⟩

theorem spec_bef_rout_kernel : min 17 29 = 17 := by
  rfl

#print axioms spec_bef_rout_oracle_bound
#print axioms spec_bef_rout_kernel
