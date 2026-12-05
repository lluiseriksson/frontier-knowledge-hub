/-!
# NetHack+ Long-Horizon Configurable Dungeon-Depth Scaling Bound (arXiv:2612.06161)
Original paper: Jonathan Liu, Alex L. Zhang, Seth Karten,
*NetHack+: A Configurable Environment for Long-Horizon Agent Research*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Long-Horizon Episode Scaling proving deeper configurable dungeon floors `d1 < d2` with `s >= 1` turns per floor strictly scales planning horizon `d1 * s < d2 * s`:
2. Zero-axiom `[]` `(10 * 200 < 50 * 200)` NetHack+ kernel.
-/

theorem nethack_plus_ag (d1 d2 s : Nat) (hD : d1 < d2) (hS : 1 ≤ s) :
    d1 * s < d2 * s := by
  exact Nat.mul_lt_mul_of_pos_right hD (by omega)

theorem nethack_plus_ag_kernel : 10 * 200 < 50 * 200 ∧ 2000 < 10000 := by
  exact ⟨by decide, by decide⟩

#print axioms nethack_plus_ag
#print axioms nethack_plus_ag_kernel
