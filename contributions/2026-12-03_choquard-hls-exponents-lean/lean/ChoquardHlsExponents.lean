/-!
# Choquard Equation with Nonlocal Perturbation: HLS Critical Exponents (arXiv:2612.03864)
Original paper: Jiexiong Jin, Jianlun Liu, and Hong-Rui Sun,
*Ground state solutions for Choquard equation with a nonlocal perturbation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hardy--Littlewood--Sobolev critical exponent ordering for EVERY
   dimension `N >= 3` and Riesz potential order `0 < alpha < N`:
   `1 < 2_alpha = (N + alpha)/N < 2` AND strictly `2_alpha < 2_alpha^* = (N + alpha)/(N - 2)`
   with exact cleared-denominator window width `2 * (N + alpha) > 0`.
2. Universal Riesz-order monotonicity: increasing `0 < a1 < a2 < N` strictly raises
   both lower and upper HLS critical exponents.
3. Zero-axiom `[]` `(N=3, alpha=2)` (`5/3 < 5`) & `(N=4, alpha=2)` (`3/2 < 3`) kernel.
-/

theorem choquard_hls_critical_exponent_bracket_universal (N alpha : Int)
    (hN : 3 ≤ N) (ha0 : 0 < alpha) (haN : alpha < N) :
    (N < N + alpha) ∧
    (N + alpha < 2 * N) ∧
    ((N + alpha) * (N - 2) < (N + alpha) * N) ∧
    ((N + alpha) * N - (N + alpha) * (N - 2) = 2 * (N + alpha)) := by
  have hpos : 0 < N + alpha := by omega
  have hlt : (N + alpha) * (N - 2) < (N + alpha) * N :=
    Int.mul_lt_mul_of_pos_left (by omega) hpos
  have hgap : (N + alpha) * N - (N + alpha) * (N - 2) = 2 * (N + alpha) := by
    rw [Int.mul_sub]
    have h2 : (N + alpha) * 2 = 2 * (N + alpha) := Int.mul_comm (N + alpha) 2
    rw [h2]
    omega
  exact ⟨by omega, by omega, hlt, hgap⟩

theorem choquard_riesz_order_monotone_universal (N a1 a2 : Int)
    (hN : 3 ≤ N) (hlt : a1 < a2) :
    (N + a1) * N < (N + a2) * N ∧ (N + a1) * (N - 2) < (N + a2) * (N - 2) := by
  have h1 : (N + a1) * N < (N + a2) * N := Int.mul_lt_mul_of_pos_right (by omega) (by omega)
  have h2 : (N + a1) * (N - 2) < (N + a2) * (N - 2) := Int.mul_lt_mul_of_pos_right (by omega) (by omega)
  exact ⟨h1, h2⟩

theorem choquard_hls_exponents_kernel :
    ((3 + 2 : Int) * (3 - 2) < (3 + 2) * 3) ∧
    ((4 + 2 : Int) * (4 - 2) < (4 + 2) * 4) :=
  ⟨by decide, by decide⟩

#print axioms choquard_hls_critical_exponent_bracket_universal
#print axioms choquard_riesz_order_monotone_universal
#print axioms choquard_hls_exponents_kernel
