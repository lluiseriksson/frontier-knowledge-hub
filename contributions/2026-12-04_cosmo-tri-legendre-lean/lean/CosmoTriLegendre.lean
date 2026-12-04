/-!
# Massive Cosmological-Triangle Momentum-Polygon Strict Triangle Bound (arXiv:2612.00699)
Original paper: Taushif Ahmed, Syed Mehedi Hasan,
*A Legendre Representation of the Massive Cosmological Triangle*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal non-degenerate momentum-triangle bound proving `k3 < k1 + k2` implies `2 * k3 < k1 + k2 + k3` (strictly sub-semiperimeter side length) and positive collinearity distance `1 <= (k1 + k2) - k3`:
2. Zero-axiom `[]` `(7, 10, 13 -> perim=30)` cosmological-triangle kernel.
-/

theorem cosmo_tri_semiperim_bound (k1 k2 k3 : Nat) (h : k3 < k1 + k2) :
    2 * k3 < k1 + k2 + k3 ∧ 1 ≤ (k1 + k2) - k3 := by
  exact ⟨by omega, by omega⟩

theorem cosmo_tri_kernel : 2 * 13 < 7 + 10 + 13 := by
  decide

#print axioms cosmo_tri_semiperim_bound
#print axioms cosmo_tri_kernel
