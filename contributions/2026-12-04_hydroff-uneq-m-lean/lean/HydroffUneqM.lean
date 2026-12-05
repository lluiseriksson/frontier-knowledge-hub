/-!
# Unequal-Mass Hydrogenic Reduced-Mass Strict Dominance Bound (arXiv:2612.06098)
Original paper: Nuzhat Anjum, Andrzej Czarnecki, Artem O. Davydov, Monica Figueroa, Ting Gao, Mohammad Rashid Taher,
*hydroff: Exact evaluation of hydrogenic atomic form factors with unequal masses*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Body Reduced-Mass Cross-Inequality proving for any two positive masses `1 <= m1, m2`, the cleared-denominator reduced mass obeys `m1 * m2 < m1 * (m1 + m2)` and `m1 * m2 < m2 * (m1 + m2)` (i.e., `mu < min m1 m2`).
2. Zero-axiom `[]` `(1 * 1836 < 1 * 1837)` hydrogenic reduced-mass kernel.
-/

theorem hydroff_uneq_m (m1 m2 : Nat) (h1 : 1 ≤ m1) (h2 : 1 ≤ m2) :
    m1 * m2 < m1 * (m1 + m2) ∧ m1 * m2 < m2 * (m1 + m2) := by
  have hA : m1 * m2 < m1 * (m1 + m2) := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  have hB : m2 * m1 < m2 * (m1 + m2) := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_comm m2 m1] at hB
  exact ⟨hA, hB⟩

theorem hydroff_uneq_m_kernel :
    1 * 1836 < 1 * (1 + 1836) ∧ 1 * 1836 < 1836 * (1 + 1836) := by
  exact ⟨by decide, by decide⟩

#print axioms hydroff_uneq_m
#print axioms hydroff_uneq_m_kernel
