/-!
# Spiked-Wishart QDA Covariance Trace Decomposition Identity (arXiv:2612.05668)
Original paper: Jia-Rui Chen,
*Spiked-Wishart Predictive QDA with Empirical-Bayes Prototype Projection for Exemplar-Free Class-Incremental Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spiked-Covariance Trace Identity proving `r <= d` signal eigenvalues `lam + sig` plus `d - r` isotropic bulk eigenvalues `sig` have exact trace `r * (lam + sig) + (d - r) * sig = r * lam + d * sig`:
2. Zero-axiom `[]` `(d = 64, r = 8, lam = 12, sig = 3 -> trace = 288)` Spiked-Wishart kernel.
-/

theorem spiked_wish_qda (d r lam sig : Nat) (hR : r ≤ d) :
    r * (lam + sig) + (d - r) * sig = r * lam + d * sig := by
  calc r * (lam + sig) + (d - r) * sig
      = (r * lam + r * sig) + (d - r) * sig := by rw [Nat.mul_add]
    _ = r * lam + (r * sig + (d - r) * sig) := by rw [Nat.add_assoc]
    _ = r * lam + (r + (d - r)) * sig := by rw [← Nat.add_mul]
    _ = r * lam + d * sig := by rw [Nat.add_sub_of_le hR]

theorem spiked_wish_qda_kernel : 8 * (12 + 3) + (64 - 8) * 3 = 8 * 12 + 64 * 3 := by
  rfl

#print axioms spiked_wish_qda
#print axioms spiked_wish_qda_kernel
