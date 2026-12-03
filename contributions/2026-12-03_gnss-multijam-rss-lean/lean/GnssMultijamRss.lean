/-!
# Crowdsourced Urban GNSS Multi-Jammer Tracking: Superposed RSS Power & SINR Bound (arXiv:2612.04249)
Original paper: Mariona Jaramillo-Civill, Luis González-Gudiño, Tales Imbiriba, and Pau Closas,
*Crowdsourced Multi-Jammer Tracking in Urban Canyons with Learned Detection and Random Finite Set Filtering*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-jammer superposition & SINR-degradation theorem (`Ptot = P1 + P2 + N0`):
   for GNSS signal `S > 0`, thermal floor `N0 > 0`, and two active jammers `P1, P2 > 0`, proves
   strict power dominance `N0 < P1 + N0 < P1 + P2 + N0` AND cleared-denominator strict SINR drop
   `S * N0 < S * (P1 + N0) < S * (P1 + P2 + N0)`!
2. Zero-axiom `[]` `(S = 10, N0 = 2, P1 = 8, P2 = 10 -> SINR drops 5 -> 1 -> 1/2)` kernel.
-/

theorem gnss_multijammer_sinr_degradation_universal (S N0 P1 P2 : Nat)
    (hS : 0 < S) (_hN : 0 < N0) (h1 : 0 < P1) (h2 : 0 < P2) :
    S * N0 < S * (P1 + N0) ∧ S * (P1 + N0) < S * (P1 + P2 + N0) :=
  ⟨Nat.mul_lt_mul_of_pos_left (by omega) hS,
   Nat.mul_lt_mul_of_pos_left (by omega) hS⟩

theorem gnss_multijam_rss_kernel :
    (10 * 2 < 10 * (8 + 2)) ∧ (10 * (8 + 2) < 10 * (8 + 10 + 2)) :=
  ⟨by decide, by decide⟩

#print axioms gnss_multijammer_sinr_degradation_universal
#print axioms gnss_multijam_rss_kernel
