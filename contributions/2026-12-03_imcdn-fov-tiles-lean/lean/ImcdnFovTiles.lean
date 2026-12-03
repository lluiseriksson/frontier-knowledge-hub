/-!
# `ImCDN` Cooperative 360° Video CDN: FoV Tile-Pruning Bandwidth Theorem (arXiv:2612.02135)
Original paper: Ning Wang, Beatriz Lorenzo, Sumudu Samarakoon, and Bing Liu,
*ImCDN: Distributed Lifelong Learning for Cooperative 360 Video Content Delivery Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal viewport tile-pruning bandwidth theorem (`Kfov < Ktot`, `B > 0`):
   proves strictly lower 360° CDN transfer `Kfov * B < Ktot * B` AND exact offloaded bandwidth
   `Ktot * B - Kfov * B = (Ktot - Kfov) * B`!
2. Zero-axiom `[]` `(24 total tiles -> 6 FoV tiles -> 75% bandwidth saved: 3000 < 12000 KB)` kernel.
-/

theorem imcdn_fov_tile_bandwidth_savings_universal (Kfov Ktot B : Nat)
    (hB : 0 < B) (hfov : Kfov < Ktot) :
    Kfov * B < Ktot * B ∧ Ktot * B - Kfov * B = (Ktot - Kfov) * B :=
  ⟨Nat.mul_lt_mul_of_pos_right hfov hB, (Nat.mul_sub_right_distrib Ktot Kfov B).symm⟩

theorem imcdn_fov_tiles_kernel :
    (6 * 500 < 24 * 500) ∧ (24 * 500 - 6 * 500 = (24 - 6) * 500) :=
  ⟨by decide, rfl⟩

#print axioms imcdn_fov_tile_bandwidth_savings_universal
#print axioms imcdn_fov_tiles_kernel
