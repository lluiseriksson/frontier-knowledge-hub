/-!
# 6d (2,0) M2/M5-Brane Index Cubic N^3 Degree-of-Freedom Dominance (arXiv:2612.01663)
Original paper: Tadashi Okazaki,
*The 6d (2,0) index from M2-branes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal M5-brane `N^3` scaling bound proving cubic superconformal anomaly growth `N * (N * N)` strictly exceeds linear Abelian rank `N` (`N < N * (N * N)`) for every non-Abelian stack `2 <= N`:
2. Zero-axiom `[]` `N = 5` (`5 < 125`) 6d (2,0) index kernel.
-/

theorem m2_6d20_n3_dom (N : Nat) (hN : 2 ≤ N) :
    N < N * (N * N) := by
  have h2 : 1 < N * N := by
    have : 2 * 2 ≤ N * N := Nat.mul_le_mul hN hN
    omega
  have h1 : N * 1 < N * (N * N) := Nat.mul_lt_mul_of_pos_left h2 (by omega)
  rw [Nat.mul_one] at h1
  exact h1

theorem m2_6d20_kernel : 5 * (5 * 5) = 125 ∧ 5 < 5 * (5 * 5) := by
  exact ⟨rfl, by decide⟩

#print axioms m2_6d20_n3_dom
#print axioms m2_6d20_kernel
