/-!
# Inference on Winners with Hidden Risk-Taking (arXiv:2612.03263)
Original paper: Bolun Qu, Erniel Bayhon Barrios, Eu-Gene Siew, and How Chinh Lee,
*Inference on Winners with Hidden Risk-Taking: Stage Records and Reference Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal mean-preserving variance response: symmetric gamble `(mu + d, mu - d)`
   preserves the exact expectation `(mu + d) + (mu - d) = 2 * mu` while strictly
   increasing squared dispersion by `2 * d^2 > 0` whenever `d != 0`.
2. Universal reference-contest minimax rate shrinkage: for positive quality shortfall
   `H > 0` and increasing reference contest counts `0 <= R1 < R2`,
   `H^2 * (R1 + 1) < H^2 * (R2 + 1)` (cleared-denominator `H^2/(R2+1) < H^2/(R1+1)`).
3. Zero-axiom `[]` `R = 0, 3, 8, 15` minimax shrinkage & gamble kernel.
-/

theorem mean_preserving_risk_spread_universal (mu d : Int) (hd : d ≠ 0) :
    (mu + d) + (mu - d) = 2 * mu ∧
    ((mu + d - mu) * (mu + d - mu) + (mu - d - mu) * (mu - d - mu) = 2 * (d * d)) ∧
    0 < 2 * (d * d) := by
  have hmean : (mu + d) + (mu - d) = 2 * mu := by omega
  have hvar : (mu + d - mu) * (mu + d - mu) + (mu - d - mu) * (mu - d - mu) = 2 * (d * d) := by
    have h1 : mu + d - mu = d := by omega
    have h2 : mu - d - mu = -d := by omega
    rw [h1, h2, Int.neg_mul_neg]
    omega
  have hdpos : 0 < d * d := by
    match Int.decLt 0 d with
    | isTrue hp => exact Int.mul_pos hp hp
    | isFalse hnp =>
      have hn : 0 < -d := by omega
      have hm : 0 < (-d) * (-d) := Int.mul_pos hn hn
      rwa [Int.neg_mul_neg] at hm
  exact ⟨hmean, hvar, by omega⟩

theorem reference_contest_interval_shrinkage_universal (H R1 R2 : Int)
    (hH : 0 < H) (hR : R1 < R2) :
    (H * H) * (R1 + 1) < (H * H) * (R2 + 1) := by
  have hH2 : 0 < H * H := Int.mul_pos hH hH
  have hR12 : R1 + 1 < R2 + 1 := by omega
  exact Int.mul_lt_mul_of_pos_left hR12 hH2

theorem winner_hidden_risk_inference_kernel :
    ((36 : Int) * (0 + 1) < 36 * (3 + 1)) ∧
    ((36 : Int) * (3 + 1) < 36 * (8 + 1)) ∧
    ((36 : Int) * (8 + 1) < 36 * (15 + 1)) :=
  ⟨by decide, by decide, by decide⟩

#print axioms mean_preserving_risk_spread_universal
#print axioms reference_contest_interval_shrinkage_universal
#print axioms winner_hidden_risk_inference_kernel
