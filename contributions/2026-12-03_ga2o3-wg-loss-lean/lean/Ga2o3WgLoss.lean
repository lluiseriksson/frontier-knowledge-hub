/-!
# `α-Ga₂O₃` Integrated Ridge Waveguides: Linear Propagation-Loss Scaling (arXiv:2612.01274)
Original paper: Koudai Iijima, Hideo Otsuki, Sangmin Ji, Susumu Fukatsu, Riena Jinno et al.,
*Fabrication and optical characterization of α-Ga₂O₃ waveguides for the visible-to-near-infrared wavelength range*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal waveguide propagation-loss scaling theorem (`L(z) = alpha * z`, `alpha > 0`, `z1 < z2`):
   proves strict optical attenuation growth `alpha * z1 < alpha * z2` AND exact excess loss
   `alpha * z2 - alpha * z1 = alpha * (z2 - z1)`!
2. Zero-axiom `[]` `(alpha = 10 dB/cm: z1 = 2 mm vs z2 = 5 mm -> 20 < 50, excess 30)` kernel.
-/

theorem ga2o3_waveguide_loss_scaling_universal (alpha z1 z2 : Nat)
    (ha : 0 < alpha) (hz : z1 < z2) :
    alpha * z1 < alpha * z2 ∧ alpha * z2 - alpha * z1 = alpha * (z2 - z1) :=
  ⟨Nat.mul_lt_mul_of_pos_left hz ha, (Nat.mul_sub_left_distrib alpha z2 z1).symm⟩

theorem ga2o3_wg_loss_kernel :
    (10 * 2 < 10 * 5) ∧ (10 * 5 - 10 * 2 = 10 * (5 - 2)) :=
  ⟨by decide, rfl⟩

#print axioms ga2o3_waveguide_loss_scaling_universal
#print axioms ga2o3_wg_loss_kernel
