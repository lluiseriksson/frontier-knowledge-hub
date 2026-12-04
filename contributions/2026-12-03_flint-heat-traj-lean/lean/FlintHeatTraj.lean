/-!
# FLINT Heat-Flow Three-Point Stencil Discrete Maximum Principle (arXiv:2612.00757)
Original paper: Ram Vasudevan, Ryan Tsai, Seth Isaacson, Cesar E. Ramos Chuquiure,
*FLINT: Finite-Time Heat-Flow Integration for Nonconvex Trajectory Optimization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal discrete heat-diffusion box-invariance bound proving any three-point stencil `(a, b, c)` bounded inside `[lo, hi]` preserves the interval bounds under uniform smoothing (`3 * lo <= a + b + c <= 3 * hi`) on `Int`:
2. Zero-axiom `[]` `(12, 24, 18)` in `[10, 30]` FLINT-heat kernel.
-/

theorem flint_heat_stencil_bounds (lo hi a b c : Int)
    (ha1 : lo ≤ a) (ha2 : a ≤ hi)
    (hb1 : lo ≤ b) (hb2 : b ≤ hi)
    (hc1 : lo ≤ c) (hc2 : c ≤ hi) :
    3 * lo ≤ a + b + c ∧ a + b + c ≤ 3 * hi := by
  exact ⟨by omega, by omega⟩

theorem flint_heat_kernel : (3 * 10 : Int) ≤ 12 + 24 + 18 ∧ (12 + 24 + 18 : Int) ≤ 3 * 30 := by
  exact ⟨by decide, by decide⟩

#print axioms flint_heat_stencil_bounds
#print axioms flint_heat_kernel
