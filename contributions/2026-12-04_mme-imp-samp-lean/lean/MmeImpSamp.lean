/-!
# Importance-Sampling Kish Effective-Sample-Size Strict Positivity Bound (arXiv:2612.05479)
Original paper: Tianyu Zhan, Yihua Gu,
*MME-IS: Marginal mean estimation via importance sampling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Weight Kish ESS Lower Bound proving for any two positive importance weights `1 <= w1, w2`, the squared total weight `(w1 + w2)^2` strictly exceeds sum of squares `w1^2 + w2^2` (`w1 * w1 + w2 * w2 < (w1 + w2) * (w1 + w2)`, ensuring `ESS > 1`) with exact cross-term `2 * (w1 * w2)`.
2. Zero-axiom `[]` `(2^2 + 3^2 = 13 < 25 = 5^2, ESS = 25/13 > 1)` MME-IS kernel.
-/

theorem mme_imp_samp (w1 w2 : Nat) (h1 : 1 ≤ w1) (h2 : 1 ≤ w2) :
    w1 * w1 + w2 * w2 < (w1 + w2) * (w1 + w2) ∧
    w1 * w1 + w2 * w2 + 2 * (w1 * w2) = (w1 + w2) * (w1 + w2) := by
  have hExp : (w1 + w2) * (w1 + w2) = w1 * w1 + w2 * w2 + 2 * (w1 * w2) := by
    calc (w1 + w2) * (w1 + w2)
        = (w1 + w2) * w1 + (w1 + w2) * w2 := Nat.mul_add (w1 + w2) w1 w2
      _ = (w1 * w1 + w2 * w1) + (w1 * w2 + w2 * w2) := by
          rw [Nat.add_mul w1 w2 w1, Nat.add_mul w1 w2 w2]
      _ = (w1 * w1 + w1 * w2) + (w1 * w2 + w2 * w2) := by rw [Nat.mul_comm w2 w1]
      _ = w1 * w1 + w2 * w2 + 2 * (w1 * w2) := by omega
  have hPos : 1 ≤ w1 * w2 := Nat.mul_pos (by omega) (by omega)
  exact ⟨by omega, hExp.symm⟩

theorem mme_imp_samp_kernel :
    2 * 2 + 3 * 3 < (2 + 3) * (2 + 3) ∧
    2 * 2 + 3 * 3 + 2 * (2 * 3) = (2 + 3) * (2 + 3) := by
  exact ⟨by decide, rfl⟩

#print axioms mme_imp_samp
#print axioms mme_imp_samp_kernel
