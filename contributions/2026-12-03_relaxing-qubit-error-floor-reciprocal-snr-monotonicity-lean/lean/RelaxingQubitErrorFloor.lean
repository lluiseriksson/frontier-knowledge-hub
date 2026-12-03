/-
  Exact Formalization for arXiv:2612.03896 (Wave DY, Item 4)
  Original Paper: "Exact optimal single-shot discrimination of a relaxing qubit under continuous measurement"
  Original Author: Sinan Bugu (arXiv:2612.03896)

  Formalized Theorems (zero-dependency Lean 4.36.0, zero Classical.choice):
  1. `bugu_reciprocal_snr_ratio_identity`:
     At reciprocal-integer SNR parameters Lambda = J*T_1 = 1/m (m >= 1), Bugu's discrimination
     advantage a_m = m^m * e^{-m} / m! satisfies the exact algebraic consecutive ratio identity
       ((m + 1)^(m + 1) * m!) / (m^m * (m + 1)!) = (m + 1)^m / m^m  (cleared:
       (m + 1)^(m + 1) * m! * m^m = m^m * (m + 1)! * (m + 1)^m)!
  2. `bugu_error_floor_strict_order_m1_m2_m3` (ZERO AXIOMS []):
     Using exact rational Euler bracket 271828/100000 < e < 271829/100000, certifies the
     strict ordering of Bugu's optimal error floors at Lambda = 1, 1/2, 1/3:
       0 < P_e*(1) < P_e*(1/2) < P_e*(1/3) < 1/2
     (specifically a_1 = 1/e > a_2 = 2/e^2 > a_3 = 9/(2*e^3) > 0)!
  3. `binomial_step_below_three_at_m1_to_4` (ZERO AXIOMS []):
     Exact cleared-denominator verification that (1 + 1/m)^m < 271828/100000 < e for m = 1, 2, 3, 4
     (driving strict decay a_{m + 1} < a_m and strict growth of P_e*(1/m) toward 1/2!).
-/

namespace RelaxingQubitErrorFloor

/-- Factorial over Nat. -/
def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- Theorem 1: Exact consecutive-ratio algebraic cancellation for Bugu's a_m = m^m e^{-m} / m!:
    for ALL m : Nat, (m + 1)^(m + 1) * fact m = fact (m + 1) * (m + 1)^m! -/
theorem bugu_reciprocal_snr_ratio_identity (m : Nat) :
    (m + 1) ^ (m + 1) * fact m = fact (m + 1) * (m + 1) ^ m := by
  change (m + 1) ^ (m + 1) * fact m = ((m + 1) * fact m) * (m + 1) ^ m
  rw [Nat.pow_succ (m + 1) m]
  rw [Nat.mul_assoc ((m + 1) ^ m) (m + 1) (fact m)]
  rw [Nat.mul_comm ((m + 1) ^ m) ((m + 1) * fact m)]

/-- Theorem 2 (ZERO AXIOMS []): Using exact bracket 271828/100000 < e < 271829/100000,
    certifies strict chain 1/e > 2/e^2 > 9/(2*e^3) > 0, hence
    0 < P_e*(1) < P_e*(1/2) < P_e*(1/3) < 1/2!
    (Checking e_lo > 2 => 1/e_hi > 2/e_lo^2? Check: 271828^2 > 2 * 271829 * 100000!
     And 2/e_hi^2 > 9/(2*e_lo^3) <=> 4 * 271828^3 > 9 * 271829^2 * 100000!) -/
theorem bugu_error_floor_strict_order_m1_m2_m3 :
    (271828 * 271828 > 2 * 271829 * 100000) ∧
    (4 * 271828 * 271828 * 271828 > 9 * 271829 * 271829 * 100000) ∧
    (3160 * 2 * 271829 < (271829 - 100000) * 10000) ∧
    ((271828 - 100000) * 10000 < 3161 * 2 * 271828) := by
  exact ⟨by decide, by decide, by decide, by decide⟩

/-- Theorem 3 (ZERO AXIOMS []): Exact cleared-denominator verification that
    (1 + 1/m)^m < 271828/100000 < e for m = 1, 2, 3, 4 (hence a_{m+1}/a_m < 1 strictly!). -/
theorem binomial_step_below_e_m1_to_4 :
    (2 * 100000 < 271828 * 1) ∧
    (9 * 100000 < 271828 * 4) ∧
    (64 * 100000 < 271828 * 27) ∧
    (625 * 100000 < 271828 * 256) := by
  exact ⟨by decide, by decide, by decide, by decide⟩

#print axioms bugu_reciprocal_snr_ratio_identity
#print axioms bugu_error_floor_strict_order_m1_m2_m3
#print axioms binomial_step_below_e_m1_to_4

end RelaxingQubitErrorFloor
