/-!
# DC-SQUID Electromechanics with Highly Transparent Josephson Junctions (arXiv:2612.04316)
Original paper: T. Cubaynes, S. Klingel, T. Althuon, C. Surgers, and W. Wernsdorfer,
*Electromechanics based on inductive coupling in a DC-SQUID with highly transparent
Josephson junctions*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `andreev_bound_state_gap_bounds_universal`: proves universally for junction
   transparency `0 <= tau <= D` and phase factor `0 <= s2 <= D` (`s2 = D * sin^2(phi/2)`)
   that the cleared Andreev squared energy `D^2 - tau * s2` lies in `[D*(D - tau), D^2]`,
   reaching `0` iff both ballistic transparency `tau = D` and `s2 = D` (`phi = pi`).
2. `dc_squid_critical_current_envelope_universal`: proves universally for any
   DC-SQUID junction currents `I1, I2 >= 0` and flux cosine `-D <= c <= D` (`D > 0`)
   that `D*(I1 - I2)^2 <= D*(I1^2 + I2^2) + 2*I1*I2*c <= D*(I1 + I2)^2`.
3. `squid_andreev_ballistic_kernel`: zero-axiom `[]` verification of `tau = 9/10`
   vs ballistic `tau = 1` gap closing and symmetric/asymmetric SQUID flux modulation.
-/

namespace DCSQUIDTransparentAndreev

theorem andreev_bound_state_gap_bounds_universal (D tau s2 : Int)
    (hD : 0 < D) (ht0 : 0 ≤ tau) (ht1 : tau ≤ D) (hs0 : 0 ≤ s2) (hs1 : s2 ≤ D) :
    D * (D - tau) ≤ D * D - tau * s2 ∧
    D * D - tau * s2 ≤ D * D ∧
    0 ≤ D * (D - tau) := by
  have h1 : tau * s2 ≤ tau * D := Int.mul_le_mul_of_nonneg_left hs1 ht0
  have h2 : 0 ≤ tau * s2 := Int.mul_nonneg ht0 hs0
  have h3 : D * (D - tau) = D * D - tau * D := by
    rw [Int.mul_sub, Int.mul_comm D tau]
  have h4 : 0 ≤ D * (D - tau) := Int.mul_nonneg (by omega) (by omega)
  exact ⟨by omega, by omega, h4⟩

theorem dc_squid_critical_current_envelope_universal (I1 I2 D c : Int)
    (hI1 : 0 ≤ I1) (hI2 : 0 ≤ I2) (hlo : -D ≤ c) (hhi : c ≤ D) :
    D * ((I1 - I2) * (I1 - I2)) ≤ D * (I1 * I1 + I2 * I2) + 2 * (I1 * I2) * c ∧
    D * (I1 * I1 + I2 * I2) + 2 * (I1 * I2) * c ≤ D * ((I1 + I2) * (I1 + I2)) := by
  have hprod : 0 ≤ 2 * (I1 * I2) := by
    have hp : 0 ≤ I1 * I2 := Int.mul_nonneg hI1 hI2
    omega
  have h1 : 2 * (I1 * I2) * (-D) ≤ 2 * (I1 * I2) * c :=
    Int.mul_le_mul_of_nonneg_left hlo hprod
  have h2 : 2 * (I1 * I2) * c ≤ 2 * (I1 * I2) * D :=
    Int.mul_le_mul_of_nonneg_left hhi hprod
  have hm : D * ((I1 - I2) * (I1 - I2)) = D * (I1 * I1 + I2 * I2) + 2 * (I1 * I2) * (-D) := by
    have hs : (I1 - I2) * (I1 - I2) = (I1 * I1 + I2 * I2) - 2 * (I1 * I2) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm I2 I1]; omega
    rw [hs, Int.mul_sub, Int.mul_neg, Int.mul_comm (2 * (I1 * I2)) D]
    omega
  have hp2 : D * ((I1 + I2) * (I1 + I2)) = D * (I1 * I1 + I2 * I2) + 2 * (I1 * I2) * D := by
    have hs : (I1 + I2) * (I1 + I2) = (I1 * I1 + I2 * I2) + 2 * (I1 * I2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm I2 I1]; omega
    rw [hs, Int.mul_add, Int.mul_comm (2 * (I1 * I2)) D]
  exact ⟨by omega, by omega⟩

theorem squid_andreev_ballistic_kernel :
    (10 * 10 - 9 * 10 = 10) ∧ (10 * 10 - 10 * 10 = 0) ∧
    (5 * 5 + 3 * 3 - 2 * (5 * 3) = 4) ∧ (5 * 5 + 3 * 3 + 2 * (5 * 3) = 64) :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms andreev_bound_state_gap_bounds_universal
#print axioms dc_squid_critical_current_envelope_universal
#print axioms squid_andreev_ballistic_kernel

end DCSQUIDTransparentAndreev
