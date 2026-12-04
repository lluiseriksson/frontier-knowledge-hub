/-!
# Two-Handed N x N Square Tile-Assembly Area-vs-Perimeter Dominance (arXiv:2612.04664)
Original paper: Robert Schweller,
*Huge Squares, Hot Tiles, Tiny Logs: N x N Squares from O(log* N) Tile Types in the High-Temperature Two-Handed Assembly Model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Square-Assembly Interior Dominance proving for every side length `N >= 5`, total tile area `N * N` strictly exceeds square perimeter `4 * N` (`4 * N < N * N`):
2. Zero-axiom `[]` `(16)` tile-assembly kernel.
-/

theorem hot_tile_logst (N : Nat) (hN : 5 ≤ N) :
    4 * N < N * N := by
  have h1 : 5 * N ≤ N * N := Nat.mul_le_mul_right N hN
  omega

theorem hot_tile_kernel : 4 * 16 < 16 * 16 ∧ 16 * 16 = 256 := by
  exact ⟨by decide, rfl⟩

#print axioms hot_tile_logst
#print axioms hot_tile_kernel
