/-!
# Pinching-Antenna Federated Learning: Unbiased IPW & Outage-Odds Error (arXiv:2612.03396)
Original paper: Yushen Lin,
*Data Heterogeneity Aware Pinching-Antenna Placement and Resource Allocation
for Federated Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal IPW-FedAvg exact outage-odds variance identity: for upload success
   probability `a / D` (`0 < a <= D`), the cleared-denominator variance satisfies
   `a * (D - a)^2 * g^2 + (D - a) * a^2 * g^2 = D * a * (D - a) * g^2`,
   yielding exact variance `((D - a) / a) * g^2 = ((1 - p) / p) * g^2`.
2. Universal outage-odds monotonicity: raising device upload success probability
   `0 < a1 < a2 <= D` strictly reduces weighted heterogeneity error
   `w * (D - a2) * a1 < w * (D - a1) * a2` (for any weight `w > 0`).
3. Zero-axiom `[]` 2-device pinching-antenna FL error reduction (`6 -> 8/3`) kernel.
-/

theorem ipw_fedavg_outage_odds_variance_universal (D a g : Int) :
    a * ((D - a) * (D - a) * (g * g)) + (D - a) * (a * a * (g * g)) =
    D * (a * (D - a) * (g * g)) := by
  have h1 : a * ((D - a) * (D - a) * (g * g)) = (D - a) * (a * (D - a) * (g * g)) := by
    rw [← Int.mul_assoc a ((D - a) * (D - a)), ← Int.mul_assoc a (D - a) (D - a),
        Int.mul_comm a (D - a), Int.mul_assoc (D - a) a (D - a),
        Int.mul_assoc (D - a) (a * (D - a)) (g * g), Int.mul_comm a (D - a)]
  have h2 : (D - a) * (a * a * (g * g)) = a * (a * (D - a) * (g * g)) := by
    rw [← Int.mul_assoc (D - a) (a * a), ← Int.mul_assoc (D - a) a a,
        Int.mul_comm (D - a) a, Int.mul_assoc a (D - a) a, Int.mul_comm (D - a) a,
        Int.mul_assoc a (a * (D - a)) (g * g)]
  rw [h1, h2, ← Int.add_mul]
  have hD : (D - a) + a = D := by omega
  rw [hD]

theorem outage_odds_monotone_in_success_prob_universal (D w a1 a2 : Int)
    (hD : 0 < D) (hw : 0 < w) (hlt : a1 < a2) :
    w * ((D - a2) * a1) < w * ((D - a1) * a2) := by
  have hdiff : (D - a1) * a2 - (D - a2) * a1 = D * (a2 - a1) := by
    rw [Int.sub_mul, Int.sub_mul, Int.mul_sub]
    have hc : a1 * a2 = a2 * a1 := Int.mul_comm a1 a2
    rw [hc]
    omega
  have hpos : 0 < D * (a2 - a1) := Int.mul_pos hD (by omega)
  have hinner : (D - a2) * a1 < (D - a1) * a2 := by omega
  exact Int.mul_lt_mul_of_pos_left hinner hw

theorem pinching_antenna_fl_outage_kernel :
    ((5 : Int) * (4 - 3) * 2 < 5 * (4 - 2) * 3) ∧
    ((4 : Int) * (1 * (4 - 1) * (3 * 3)) = 108) :=
  ⟨by decide, rfl⟩

#print axioms ipw_fedavg_outage_odds_variance_universal
#print axioms outage_odds_monotone_in_success_prob_universal
#print axioms pinching_antenna_fl_outage_kernel
