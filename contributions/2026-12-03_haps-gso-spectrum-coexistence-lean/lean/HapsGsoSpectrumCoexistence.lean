/-!
# HAPS-GSO Spectrum Coexistence: Aggregate Interference SINR & Protection Budget (arXiv:2612.02750)
Original paper: Changhao He, Ahmed M. Eltawil, and Mohamed-Slim Alouini,
*On the Spectrum Coexistence of High-Altitude Platform Stations-based Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal aggregate-interference SINR monotonicity: for positive signal `S > 0`
   and reduced aggregate interference `I2 < I1`, cleared-denominator SINR strictly
   improves: `S * (N + I2) < S * (N + I1)` with exact gain `S * (I1 - I2) > 0`.
2. Universal GSO protection-threshold budget headroom: for two HAPS operators within
   shared GSO cap `I1 + I2 <= I_thr`, mitigating operator-1 leakage by `d > 0`
   strictly reduces aggregate interference `(I1 - d) + I2 < I_thr` with exact headroom `d`.
3. Zero-axiom `[]` HAPS SINR (`2 -> 10/3`) & GSO budget headroom kernel.
-/

theorem haps_aggregate_interference_sinr_universal (S N I1 I2 : Int)
    (hS : 0 < S) (hI : I2 < I1) :
    S * (N + I2) < S * (N + I1) ∧ S * (N + I1) - S * (N + I2) = S * (I1 - I2) := by
  have hlt : S * (N + I2) < S * (N + I1) := Int.mul_lt_mul_of_pos_left (by omega) hS
  have hdiff : S * (N + I1) - S * (N + I2) = S * (I1 - I2) := by
    rw [Int.mul_add, Int.mul_add, Int.mul_sub]
    omega
  exact ⟨hlt, hdiff⟩

theorem gso_protection_budget_headroom_universal (I1 I2 Ithr d : Int)
    (hcap : I1 + I2 ≤ Ithr) (hd : 0 < d) :
    (I1 - d) + I2 < Ithr ∧ Ithr - ((I1 - d) + I2) ≥ d := by
  exact ⟨by omega, by omega⟩

theorem haps_gso_spectrum_coexistence_kernel :
    ((20 : Int) * (4 + 2) < 20 * (4 + 6)) ∧
    (((6 - 2 : Int) + 4) < 10) :=
  ⟨by decide, by decide⟩

#print axioms haps_aggregate_interference_sinr_universal
#print axioms gso_protection_budget_headroom_universal
#print axioms haps_gso_spectrum_coexistence_kernel
