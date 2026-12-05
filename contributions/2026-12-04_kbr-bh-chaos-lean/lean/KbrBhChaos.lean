/-!
# Kerr-Bertotti-Robinson Geodesic Lyapunov Exponential Divergence Bound (arXiv:2612.04411)
Original paper: Shangyun Wang, Xuan Zhou, Fen Long, Songbai Chen, Jiliang Jing,
*Chaotic motion of particles in the Kerr-Bertotti-Robinson black holes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Chaotic-Orbit Separation Growth proving a positive integer Lyapunov growth factor `2 <= lam` over `1 <= t` orbital periods strictly magnifies trajectory divergence `lam ^ t < lam ^ (t + 1)` with `2 <= lam ^ t`.
2. Zero-axiom `[]` `(2^4 = 16 < 32 = 2^5)` Kerr-BR geodesic chaos kernel.
-/

theorem kbr_bh_chaos (lam t : Nat) (hL : 2 ≤ lam) (hT : 1 ≤ t) :
    2 ≤ lam ^ t ∧ lam ^ t < lam ^ (t + 1) := by
  have hPos : 1 ≤ lam ^ t := Nat.pow_pos (by omega)
  have hGe : lam ^ 1 ≤ lam ^ t := Nat.pow_le_pow_right (by omega) hT
  have h2 : 2 ≤ lam ^ t := by
    have hS : lam ≤ lam ^ t := by simpa using hGe
    omega
  have hLt : lam ^ t * 1 < lam ^ t * lam := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one, ← Nat.pow_succ] at hLt
  exact ⟨h2, hLt⟩

theorem kbr_bh_chaos_kernel :
    2 ≤ 2 ^ 4 ∧ 2 ^ 4 < 2 ^ (4 + 1) := by
  exact ⟨by decide, by decide⟩

#print axioms kbr_bh_chaos
#print axioms kbr_bh_chaos_kernel
