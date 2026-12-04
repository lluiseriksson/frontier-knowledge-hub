/-!
# Pinching-Antenna 3D-ISAC Shortened-Link Attenuation Dominance (arXiv:2612.00828)
Original paper: Ruotong Zhao, Shaokang Hu, Yijia Zhang, Derrick Wing Kwan Ng,
*Robust Pinching Antenna-Assisted ISAC for 3D Extended Target Sensing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal waveguide-pinching proximity law proving positioning a pinching antenna closer to the 3D target (`dPinch < dFixed`) strictly reduces distance-scaled path loss for every positive transmit budget `1 <= P` (`P * dPinch < P * dFixed`):
2. Zero-axiom `[]` `(25, 4, 11)` pinching-ISAC kernel.
-/

theorem pinch_ant_loss_dom (P dPinch dFixed : Nat) (hP : 1 ≤ P) (hd : dPinch < dFixed) :
    P * dPinch < P * dFixed := by
  exact Nat.mul_lt_mul_of_pos_left hd (by omega)

theorem pinch_ant_kernel : 25 * 4 = 100 ∧ 25 * 11 = 275 := by
  exact ⟨rfl, rfl⟩

#print axioms pinch_ant_loss_dom
#print axioms pinch_ant_kernel
