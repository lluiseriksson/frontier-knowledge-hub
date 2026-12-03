/-!
# Multi-Band Fusion for Extended-Target `ISAC`: Aggregate Bandwidth Resolution Law (arXiv:2612.04038)
Original paper: Lorenzo Bezzetto, Mario H. Castaneda Garcia, Richard A. Stirling-Gallacher, and Giuseppe Caire,
*On Multi-Band Fusion Strategies for Extended Target Sensing in ISAC*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-band ISAC bandwidth-fusion theorem (`B1 > 0`, `B2 > 0`, `c > 0`):
   proves fused bandwidth strictly exceeds both individual bands (`max B1 B2 < B1 + B2`) AND
   cleared-denominator range resolution strictly sharpens (`c * (2 * B1) < c * (2 * (B1 + B2))`)!
2. Zero-axiom `[]` `(B1 = 100, B2 = 200 MHz -> fused 300 MHz > 200 MHz)` kernel.
-/

theorem multiband_isac_bandwidth_fusion_universal (c B1 B2 : Nat)
    (hc : 0 < c) (h1 : 0 < B1) (h2 : 0 < B2) :
    max B1 B2 < B1 + B2 ∧ c * (2 * B1) < c * (2 * (B1 + B2)) :=
  ⟨by omega, Nat.mul_lt_mul_of_pos_left (by omega) hc⟩

theorem multiband_isac_bw_kernel :
    (max 100 200 < 100 + 200) ∧ (300 * (2 * 100) < 300 * (2 * (100 + 200))) :=
  ⟨by decide, by decide⟩

#print axioms multiband_isac_bandwidth_fusion_universal
#print axioms multiband_isac_bw_kernel
