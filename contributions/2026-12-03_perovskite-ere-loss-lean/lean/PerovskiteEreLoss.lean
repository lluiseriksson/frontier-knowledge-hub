/-!
# Perovskite Solar Cell External Radiative Efficiency: Recombination-Loss Monotonicity (arXiv:2612.04295)
Original paper: Mor Fiegenbaum-Raz, Tamir Yeshurun, Stav Rahmany, Tal Binyamin, Lioz Etgar, et al.,
*Elucidating Bulk and Interfacial Recombination Losses in Perovskite Solar Cells Using Spatial External Luminescence Efficiency*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal perovskite radiative-efficiency passivation theorem:
   for radiative rate `kr > 0`, bulk nonradiative rate `kb >= 0`, and passivated interfacial rates
   `ki2 < ki1`, proves cleared-denominator strict ERE improvement:
   `kr * (kr + kb + ki2) < kr * (kr + kb + ki1)` (i.e. `ERE(ki1) < ERE(ki2)`) AND `ERE < 1`!
2. Zero-axiom `[]` `(kr=1, kb=4, ki1=15 -> ERE=1/20 < 1/10 = ERE at ki2=5)` kernel.
-/

theorem perovskite_ere_interface_passivation_universal (kr kb ki1 ki2 : Nat)
    (hkr : 0 < kr) (hki : ki2 < ki1) :
    kr * (kr + kb + ki2) < kr * (kr + kb + ki1) ∧
    kr < kr + kb + ki1 :=
  ⟨Nat.mul_lt_mul_of_pos_left (by omega) hkr, by omega⟩

theorem perovskite_ere_loss_kernel :
    (1 * (1 + 4 + 5) < 1 * (1 + 4 + 15)) ∧ (1 + 4 + 5 = 10) ∧ (1 + 4 + 15 = 20) :=
  ⟨by decide, rfl, rfl⟩

#print axioms perovskite_ere_interface_passivation_universal
#print axioms perovskite_ere_loss_kernel
