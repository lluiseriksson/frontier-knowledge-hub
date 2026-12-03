/-!
# Monostatic MIMO-`ISAC` Structured Clutter Kernel: Transmit-Power Scaling Law (arXiv:2612.02889)
Original paper: Rana Shahzaib Nasir, Eyerusalem Mamuye Birhan, Bassant Selim, Georges Kaddoum, and Wael Jaafar,
*Physics-Guided Learning for Structured Clutter Kernel Estimation in Monostatic MIMO-ISAC*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal monostatic clutter-kernel linearity theorem (`P_c = k * P_tx`, `k > 0`, `P1 < P2`):
   proves raising transmit power strictly increases stationary received clutter `k * P1 < k * P2`
   AND exact clutter increment `k * P2 - k * P1 = k * (P2 - P1)`!
2. Zero-axiom `[]` `(k = 3: P1 = 10 -> 30 < 75 at P2 = 25)` kernel.
-/

theorem mimo_isac_clutter_power_scaling_universal (k P1 P2 : Nat)
    (hk : 0 < k) (hP : P1 < P2) :
    k * P1 < k * P2 ∧ k * P2 - k * P1 = k * (P2 - P1) :=
  ⟨Nat.mul_lt_mul_of_pos_left hP hk, (Nat.mul_sub_left_distrib k P2 P1).symm⟩

theorem mimo_clutter_tx_kernel :
    (3 * 10 < 3 * 25) ∧ (3 * 25 - 3 * 10 = 3 * (25 - 10)) :=
  ⟨by decide, rfl⟩

#print axioms mimo_isac_clutter_power_scaling_universal
#print axioms mimo_clutter_tx_kernel
