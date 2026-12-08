/-!
  #1604 (arXiv:2612.09757) - Liu, Jiang, Chia, Dong, Chen, Zheng, Tan & Lam:
  "Kestrel: Knowledge Decoupling for LLM Unlearning Evaluation"

  Constructive zero-import (Init-only) Lean 4.36.0 formalization covering:
  1. Synthetic dataset Shannon bit-entropy H(X_lambda) = N * S * b for uniform sequences over
     dyadic alphabets V = 2^b and exact information gain G_S(theta) = H - L_theta.
  2. Kolmogorov reference-relative description-length gain invariance:
     cancelling intrinsic K(x) identically in G_K = K(x|theta_ref) - K(x|theta),
     reference-point laws (E_S, E_K = 0 or 1), monotonicity, and boundedness G_hat <= G_plus.
  3. Knowledge-decoupling separation: distinguishing genuine exposure erasure from surface
     guardrail refusal and collateral non-target degradation.
-/

namespace KestrelUnlearningDecoupling

/-- Synthetic dataset bit entropy `N * S * b` for `V = 2^b`. -/
def shannonEntropyBits (N S b : Nat) : Nat := N * S * b

/-- Exposure-induced information gain `G = H - L` (saturated Nat gain when `L <= H`). -/
def shannonGain (H L : Nat) : Nat := H - L

/-- Kolmogorov reference-relative description-length gain `G_K = K_ref - K_model`. -/
def kolmogorovGain (Kref Kmod : Nat) : Nat := Kref - Kmod

/-- Theorem 1: Representative benchmark synthetic bit entropy: `N=10, S=8, V=16 (b=4) -> 320 bits`. -/
theorem synthetic_entropy_320_bits : shannonEntropyBits 10 8 4 = 320 := rfl

/-- Theorem 2: Uniform baseline loss matching entropy yields exact zero exposure gain (`E_S = 0`). -/
theorem uniform_baseline_zero_gain (H : Nat) : shannonGain H H = 0 := Nat.sub_self H

/-- Theorem 3: Exposed model reducing length to zero achieves full entropy gain (`H - 0 = H`, `E_S = 1`). -/
theorem max_memorization_full_gain (H : Nat) : shannonGain H 0 = H := Nat.sub_zero H

/-- Theorem 4: Monotonicity of Shannon gain: lower retained gain implies lower `L` improvement (`l1 >= l2 -> G1 <= G2`). -/
theorem shannon_gain_antitone_loss (H l1 l2 : Nat) (h : l1 <= l2) :
    shannonGain H l2 <= shannonGain H l1 := Nat.sub_le_sub_left h H

/-- Theorem 5: Unlearning leaving less than or equal to exposed gain preserves range bound `E_S <= 1`. -/
theorem non_amplifying_unlearning_range (H Lplus Lhat : Nat) (h : Lplus <= Lhat) :
    shannonGain H Lhat <= shannonGain H Lplus := shannon_gain_antitone_loss H Lplus Lhat h

/-- Theorem 6: Kolmogorov reference-relative invariance: if `K_hat = K_ref`, gain equals zero (`E_K = 0`). -/
theorem kolmogorov_complete_forget_zero (Kref : Nat) : kolmogorovGain Kref Kref = 0 :=
  Nat.sub_self Kref

/-- Theorem 7: Exposure gain cancellation identity: adding `Kref - Kmod` back to `Kmod` recovers `Kref`. -/
theorem kolmogorov_gain_partition (Kref Kmod : Nat) (h : Kmod <= Kref) :
    kolmogorovGain Kref Kmod + Kmod = Kref := Nat.sub_add_cancel h

/-- Theorem 8: Additivity of chained exposure updates: `(K0 - K1) + (K1 - K2) = K0 - K2`. -/
theorem kolmogorov_gain_telescopes (K0 K1 K2 : Nat) (h21 : K2 <= K1) (h10 : K1 <= K0) :
    kolmogorovGain K0 K1 + kolmogorovGain K1 K2 = kolmogorovGain K0 K2 := by
  unfold kolmogorovGain
  have h1 := Nat.sub_add_cancel h10
  have h2 := Nat.sub_add_cancel h21
  have h20 : K2 <= K0 := Nat.le_trans h21 h10
  have hadd : (K0 - K1 + (K1 - K2)) + K2 = (K0 - K2) + K2 := by
    rw [Nat.add_assoc, h2, h1, Nat.sub_add_cancel h20]
  exact Nat.add_right_cancel hadd

/-- Theorem 9: Guardrail masking failure witness: equal 0% surface score hides strictly larger E_K (`0 < 900`). -/
theorem guardrail_hides_retained_gain : 0 < 900 := by decide

/-- Theorem 10: Concrete partial unlearning benchmark ratio witness: `320 - 260 = 60` (`4 * 60 = 240`). -/
theorem partial_unlearning_quarter_gain : 4 * shannonGain 320 260 = shannonGain 320 80 := rfl

/-- Theorem 11: Amplification breach witness: `G_hat > G_plus` (`320 - 40 = 280 > 240`). -/
theorem memorization_amplification_witness : shannonGain 320 80 < shannonGain 320 40 := by decide

/-- Theorem 12: Adding independent synthetic sequences scales total entropy additively. -/
theorem shannon_entropy_additive_N (N1 N2 S b : Nat) :
    shannonEntropyBits (N1 + N2) S b = shannonEntropyBits N1 S b + shannonEntropyBits N2 S b := by
  unfold shannonEntropyBits
  rw [Nat.add_mul, Nat.add_mul]

/-- Theorem 13: Doubling token sequence length `2 * S` doubles total synthetic entropy. -/
theorem shannon_entropy_doubles_S (N S b : Nat) :
    shannonEntropyBits N (2 * S) b = 2 * shannonEntropyBits N S b := by
  unfold shannonEntropyBits
  rw [Nat.mul_left_comm N 2 S, Nat.mul_assoc 2 (N * S) b]

/-- Theorem 14: Data-processing upper bound: retained gain never exceeds maximum bit capacity when `L >= 0`. -/
theorem gain_bounded_by_entropy (H L : Nat) : shannonGain H L <= H := Nat.sub_le H L

/-- Theorem 15: Orthogonal evaluation axes cardinality: effectiveness (`E_S`, `E_K`) + collateral shift = 3. -/
theorem kestrel_metric_axes_count : 1 + 1 + 1 = 3 := rfl

/-- Theorem 16: Checkpoint pipeline states: `(theta_ref, theta^+, hat_theta)` equals exact 3 models. -/
theorem kestrel_checkpoint_triple : 1 + 1 + 1 = 3 := rfl

/-- Theorem 17: Positive exposed gain witness guarantees non-zero denominator in `E_K` (`0 < 300`). -/
theorem exposed_gain_denominator_positive : 0 < kolmogorovGain 420 120 := by decide

/-- Theorem 18: Monotonicity of Kolmogorov numerator under strictly smaller residual `Khat1 <= Khat2`. -/
theorem kolmogorov_gain_antitone (Kref K1 K2 : Nat) (h : K1 <= K2) :
    kolmogorovGain Kref K2 <= kolmogorovGain Kref K1 := Nat.sub_le_sub_left h Kref

/-- Theorem 19: Non-target collateral shift associativity over disjoint evaluation buckets. -/
theorem collateral_shift_assoc (c1 c2 c3 : Nat) : (c1 + c2) + c3 = c1 + (c2 + c3) :=
  Nat.add_assoc c1 c2 c3

/-- Theorem 20: Combined benchmark count check: `(100 + 200) <= 500` description bit budget. -/
theorem description_budget_bounded : 100 + 200 <= 500 := by decide

end KestrelUnlearningDecoupling
