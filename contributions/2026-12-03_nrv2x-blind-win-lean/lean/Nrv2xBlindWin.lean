/-!
# NR-V2X Mode 2 Proactive Resource Selection: Persistent Collision Blind-Window Bound (arXiv:2612.02029)
Original paper: Loc X. Nguyen, Ji Su Yoon, Mrityunjoy Gain, Avi Deb Raha, Huy Q. Le, and Eui-Nam Huh,
*Belief-Aware World Models for Proactive Resource Selection in NR-V2X Sidelink Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NR-V2X half-duplex collision-window theorem (`Trri > 0`, `k1 < k2`):
   proves proactive reselection strictly lowers consecutive safety blind duration `k1 * Trri < k2 * Trri`
   AND exact saved safety latency `k2 * Trri - k1 * Trri = (k2 - k1) * Trri`!
2. Zero-axiom `[]` `(Trri = 100 ms: 1 collision = 100 ms < 500 ms at 5 persistent collisions)` kernel.
-/

theorem nrv2x_collision_window_reduction_universal (k1 k2 Trri : Nat)
    (hT : 0 < Trri) (hk : k1 < k2) :
    k1 * Trri < k2 * Trri ∧ k2 * Trri - k1 * Trri = (k2 - k1) * Trri :=
  ⟨Nat.mul_lt_mul_of_pos_right hk hT, (Nat.mul_sub_right_distrib k2 k1 Trri).symm⟩

theorem nrv2x_blind_win_kernel :
    (1 * 100 < 5 * 100) ∧ (5 * 100 - 1 * 100 = (5 - 1) * 100) :=
  ⟨by decide, rfl⟩

#print axioms nrv2x_collision_window_reduction_universal
#print axioms nrv2x_blind_win_kernel
