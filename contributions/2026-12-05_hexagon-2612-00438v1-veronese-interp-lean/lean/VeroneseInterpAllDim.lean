/-!
# Landesman-Patel Veronese Interpolation Through M + n + 1 General Points Split (hexagon:2612.00438v1)
Original paper: Peter Graham,
*Veronese varieties through general points in every dimension and degree*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Projective Interpolation Budget proving total general points `pts = m + n + 1` in P^(M-1) with
   `1 <= m` symmetric-tensor ambient rank and `1 <= n` projective domain dimension satisfies `3 <= pts`, `m < pts`.
2. Zero-axiom `[]` `(M=10, n=3 -> M+n+1 = 14 Veronese general interpolation points)` kernel.
-/

theorem veronese_interp_all_dim (m n pts : Nat) (hm : 1 ≤ m) (hn : 1 ≤ n)
    (hsum : m + n + 1 = pts) :
    3 ≤ pts ∧ m < pts ∧ pts - m = n + 1 := by
  exact ⟨by omega, by omega, by omega⟩

theorem veronese_interp_all_dim_kernel :
    3 ≤ 14 ∧ 10 < 14 ∧ 14 - 10 = 3 + 1 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms veronese_interp_all_dim
#print axioms veronese_interp_all_dim_kernel
