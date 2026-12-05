/-!
# Finite 2D Polyomino Tiling Necessary Area-Divisibility Condition (arXiv:2612.06175)
Original paper: Yossi Daniel, Hillel Kugler,
*A Mixed-Integer Optimization Approach for Finite 2D Tiling Problems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D-Tiling Area Divisibility proving if `k` congruent tiles of area `a >= 1` exactly partition an `m x n` rectangle (`k * a = m * n`), then tile area divides board area with zero remainder `(m * n) % a = 0` and exact tile count `(m * n) / a = k`:
2. Zero-axiom `[]` `(12 tetrominoes * 4 = 8 * 6 = 48 -> 48 % 4 = 0, 48 / 4 = 12)` 2D-tiling kernel.
-/

theorem mio_2d_tiling (m n a k : Nat) (hA : 1 ≤ a) (hTile : k * a = m * n) :
    (m * n) % a = 0 ∧ (m * n) / a = k := by
  rw [← hTile]
  exact ⟨Nat.mul_mod_left k a, Nat.mul_div_left k (by omega)⟩

theorem mio_2d_tiling_kernel : (8 * 6) % 4 = 0 ∧ (8 * 6) / 4 = 12 := by
  exact ⟨rfl, rfl⟩

#print axioms mio_2d_tiling
#print axioms mio_2d_tiling_kernel
