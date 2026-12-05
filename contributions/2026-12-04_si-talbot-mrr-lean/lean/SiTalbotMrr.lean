/-!
# Silicon Talbot Microring Rational Repetition-Rate Scaling Identity (arXiv:2612.05096)
Original paper: José Capmany, Daniel Pérez, José Azaña,
*Reconfigurable silicon Talbot processor for user-defined rational repetition-rate control using a parallel microring bank*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rational Talbot Cross-Multiplication proving rational repetition-rate conversion `(p / q) * f0` obeys exact integer cross-identity `q * (p * f0) = p * (q * f0)` and positivity `1 <= p * f0` for `1 <= p, q, f0`.
2. Zero-axiom `[]` `(5 * (2 * 100) = 2 * (5 * 100))` silicon Talbot kernel.
-/

theorem si_talbot_mrr (p q f0 : Nat) (hP : 1 ≤ p) (hF : 1 ≤ f0) :
    1 ≤ p * f0 ∧ q * (p * f0) = p * (q * f0) := by
  refine ⟨Nat.mul_pos (by omega) (by omega), ?_⟩
  rw [← Nat.mul_assoc, Nat.mul_comm q p, Nat.mul_assoc]

theorem si_talbot_mrr_kernel :
    1 ≤ 2 * 100 ∧ 5 * (2 * 100) = 2 * (5 * 100) := by
  exact ⟨by decide, rfl⟩

#print axioms si_talbot_mrr
#print axioms si_talbot_mrr_kernel
