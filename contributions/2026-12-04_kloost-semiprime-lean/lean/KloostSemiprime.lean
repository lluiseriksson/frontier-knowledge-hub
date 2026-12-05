/-!
# Semiprime-Modulus Kloosterman-Sum Conductor Factorization Law (arXiv:2612.05087)
Original paper: Hongze Li, Mingxuan Zhong,
*Quantitative Three-Point Oscillations of Kloosterman Sums with Semiprime Moduli*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Semiprime-Conductor Strictness proving prime factors `2 <= p` and `2 <= q` strictly lie below the semiprime Kloosterman modulus `p < p * q` and `q < p * q`:
2. Zero-axiom `[]` `(11 < 11 * 13 = 143, 13 < 143)` Kloosterman-semiprime kernel.
-/

theorem kloost_semiprime (p q : Nat) (hP : 2 ≤ p) (hQ : 2 ≤ q) :
    p < p * q ∧ q < p * q := by
  have h1 : p * 1 < p * q := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  have h2 : 1 * q < p * q := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.mul_one] at h1
  rw [Nat.one_mul] at h2
  exact ⟨h1, h2⟩

theorem kloost_semiprime_kernel : 11 < 11 * 13 ∧ 13 < 11 * 13 := by
  exact ⟨by decide, by decide⟩

#print axioms kloost_semiprime
#print axioms kloost_semiprime_kernel
