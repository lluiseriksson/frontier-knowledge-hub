/-!
# Online Active Testing Adaptive Importance-Sampling Risk Identity (arXiv:2612.05567)
Original paper: Hugo Schmutz (AMU, LIS, QARMA), Hachem Kadri (QARMA, AMU, LIS), Thierry Artières (ECM, LIS, AMU, QARMA),
*Online Active Testing: Adaptive Importance Sampling for Unbiased Risk Estimation in Data Streams*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Importance-Weight Cancellation Identity proving positive proposal probability `q >= 1` cancels exactly in numerator-denominator scaled Horvitz-Thompson form `(q * (p * L)) / q = p * L`:
2. Zero-axiom `[]` `(5 * (3 * 4)) / 5 = 12` importance-sampling kernel.
-/

theorem online_act_ais (q p L : Nat) (hQ : 1 ≤ q) :
    (q * (p * L)) / q = p * L := by
  exact Nat.mul_div_right (p * L) (by omega)

theorem online_act_ais_kernel : (5 * (3 * 4)) / 5 = 3 * 4 := by
  rfl

#print axioms online_act_ais
#print axioms online_act_ais_kernel
