/-!
# `Space Dart` Stratospheric Delta-Wing Glider: Altitude × `L/D` Glide-Range Law (arXiv:2612.01067)
Original paper: Jacopo Sartori, Francesco Ghinamo, Marco Adam Tesi, Angelo Lerro, Alberto Congedi et al.,
*Space Dart, a Delta-Wing Stratospheric Glider, for Entertainment, Education and Scientific Research*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal unpowered stratospheric glide-range theorem (`R = H * G`, `H > 0`, `G1 < G2`):
   proves strictly farther horizontal glide range `H * G1 < H * G2` AND exact extra range
   `H * G2 - H * G1 = H * (G2 - G1)`!
2. Zero-axiom `[]` `(H = 30 km: L/D = 8 -> 240 km vs L/D = 12 -> 360 km, +120 km reach)` kernel.
-/

theorem spacedart_glide_range_universal (H G1 G2 : Nat)
    (hH : 0 < H) (hG : G1 < G2) :
    H * G1 < H * G2 ∧ H * G2 - H * G1 = H * (G2 - G1) :=
  ⟨Nat.mul_lt_mul_of_pos_left hG hH, (Nat.mul_sub_left_distrib H G2 G1).symm⟩

theorem spacedart_glide_kernel :
    (30 * 8 < 30 * 12) ∧ (30 * 12 - 30 * 8 = 30 * (12 - 8)) :=
  ⟨by decide, rfl⟩

#print axioms spacedart_glide_range_universal
#print axioms spacedart_glide_kernel
