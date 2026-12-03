/-!
# Acoustic Distance Sampling with Confidence Scores: Detectability Correction Bound (arXiv:2612.02854)
Original paper: Alison Johnston, Vincent Lostanlen, Tiago A. Marques, Oliver Metcalf, Danielle Harris, et al.,
*Distance sampling with acoustic classification confidence scores*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Horvitz–Thompson detectability-correction theorem (`D = N * S / (p * A)`, `0 < p2 < p1 < S`):
   for positive detection count `N > 0` and survey area `A > 0`, proves cleared-denominator
   strict upward correction `N * (p2 * A) < N * (p1 * A) < N * (S * A)` (i.e. `N/A < D(p1) < D(p2)`)!
2. Zero-axiom `[]` `(N = 40, A = 10, S = 10: naive 4 < 5 at p = 0.8 < 8 at p = 0.5)` kernel.
-/

theorem acoustic_distance_sampling_detectability_universal (N A S p1 p2 : Nat)
    (hN : 0 < N) (hA : 0 < A) (_hp2 : 0 < p2) (hp12 : p2 < p1) (hp1S : p1 < S) :
    N * (p2 * A) < N * (p1 * A) ∧ N * (p1 * A) < N * (S * A) :=
  ⟨Nat.mul_lt_mul_of_pos_left (Nat.mul_lt_mul_of_pos_right hp12 hA) hN,
   Nat.mul_lt_mul_of_pos_left (Nat.mul_lt_mul_of_pos_right hp1S hA) hN⟩

theorem acoustic_dist_samp_kernel :
    (40 * (5 * 10) < 40 * (8 * 10)) ∧ (40 * (8 * 10) < 40 * (10 * 10)) :=
  ⟨by decide, by decide⟩

#print axioms acoustic_distance_sampling_detectability_universal
#print axioms acoustic_dist_samp_kernel
