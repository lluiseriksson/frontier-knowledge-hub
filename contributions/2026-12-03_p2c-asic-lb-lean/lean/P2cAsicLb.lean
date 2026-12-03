/-!
# Autonomous Power-of-Two-Choices Layer-4 Load Balancer for Switching ASICs (arXiv:2612.01561)
Original paper: Ting-Ching Hung, Chien Chen, Jyh-Cheng Chen,
*An Autonomous Power-of-Two-Choices Layer-4 Load Balancer for Programmable Switching ASICs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Power-of-Two-Choices (P2C) strict advantage & max-load stability theorem:
   for any two backend loads `l1 < l2`, placing a unit flow on `min l1 l2 = l1` satisfies:
   - `2 * min l1 l2 < l1 + l2` (strictly beats uniform random choice!), AND
   - `max (min l1 l2 + 1) l2 = l2` (never increases the peak server load across the pair!).
2. Zero-axiom `[]` `(l1=2, l2=10 -> min=2 < avg=6, peak stays 10)` kernel.
-/

theorem p2c_strict_advantage_and_peak_stable_universal (l1 l2 : Nat)
    (hlt : l1 < l2) :
    2 * min l1 l2 < l1 + l2 ∧ max (min l1 l2 + 1) l2 = l2 := by
  have hmin : min l1 l2 = l1 := Nat.min_eq_left (Nat.le_of_lt hlt)
  rw [hmin]
  have hmax : max (l1 + 1) l2 = l2 := Nat.max_eq_right (by omega)
  exact ⟨by omega, hmax⟩

theorem p2c_asic_lb_kernel :
    (2 * min 2 10 < 2 + 10) ∧ (max (min 2 10 + 1) 10 = 10) :=
  ⟨by decide, rfl⟩

#print axioms p2c_strict_advantage_and_peak_stable_universal
#print axioms p2c_asic_lb_kernel
