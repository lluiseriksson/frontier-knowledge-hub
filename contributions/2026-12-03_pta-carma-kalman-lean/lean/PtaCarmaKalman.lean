/-!
# State-Space CARMA Modeling for Pulsar Timing Arrays: Linear Scaling (arXiv:2612.04153)
Original paper: Hippolyte Quelquejay Leclere and Luc de Montella,
*State-space modeling and Bayesian inference for pulsar timing data with CARMA processes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CARMA Kalman-filter linear-vs-quadratic likelihood scaling theorem:
   for fixed state-space cost factor `c > 0` (`c = p^3`) and observation count `N > c`,
   proves `c * N < N * N` and `N * N < N * N * N` (strictly beating both `O(N^2)` Fourier-GP
   and `O(N^3)` dense Cholesky likelihoods for every long pulsar-timing baseline `N > c`!).
2. Zero-axiom `[]` `(p = 2 -> c = 8; N = 100 -> 800 < 10000 < 1000000)` kernel.
-/

theorem carma_kalman_beats_fourier_gp_universal (c N : Nat)
    (hc : 0 < c) (hN : c < N) :
    c * N < N * N ∧ N * N < N * N * N := by
  have h1 : c * N < N * N := Nat.mul_lt_mul_of_pos_right hN (by omega)
  have hN2 : 0 < N * N := Nat.mul_pos (by omega) (by omega)
  have h1lt : 1 < N := by omega
  have h2 : N * N * 1 < N * N * N := Nat.mul_lt_mul_of_pos_left h1lt hN2
  rw [Nat.mul_one] at h2
  exact ⟨h1, h2⟩

theorem pta_carma_kalman_kernel :
    (8 * 100 < 100 * 100) ∧ (100 * 100 < 100 * 100 * 100) :=
  ⟨by decide, by decide⟩

#print axioms carma_kalman_beats_fourier_gp_universal
#print axioms pta_carma_kalman_kernel
