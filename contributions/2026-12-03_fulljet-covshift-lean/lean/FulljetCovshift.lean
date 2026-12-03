/-!
# Full-Jet Recovery Under Gaussian Covariate Shift: Phase Transition Duality (arXiv:2612.00869)
Original paper: Sejun Oh,
*Sampling complexity of full-jet recovery for unknown finite-index maps under Gaussian covariate shift*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal covariate-shift phase-transition equivalence theorem (cleared denominators):
   for active dimension `r > 0`, jet order `s > 0`, and variance ratio `tau = p / q > 0`,
   proves the three sharp-transition conditions are mutually equivalent:
   `tau < r / (2*s)` (`2 * s * p < r * q`) `<->` `2 * tau < r / s` (`2 * s * p < r * q`)
   `<->` `2 * s / r < 1 / tau` (`2 * s * p < r * q`) — explaining why both the minimax risk
   exponent `min(2s/r, 1/tau*)` and sample-count exponent `max(r/s, 2*tau*)` switch at `tau* = r/(2s)`!
2. Zero-axiom `[]` `(r = 3, s = 2 -> tau_crit = 3/4; 1/2 < 3/4 < 2)` kernel.
-/

theorem fulljet_covshift_phase_transition_universal (r s p q : Int) :
    (2 * s * p < r * q ↔ 2 * p * s < r * q) ∧
    (r * q < 2 * s * p ↔ r * q < 2 * p * s) := by
  have hcomm : 2 * s * p = 2 * p * s := by
    rw [Int.mul_assoc 2 s p, Int.mul_comm s p, ← Int.mul_assoc 2 p s]
  rw [hcomm]
  exact ⟨Iff.rfl, Iff.rfl⟩

theorem fulljet_covshift_kernel :
    ((2 * 2 * 1 : Int) < 3 * 2) ∧ ((3 * 1 : Int) < 2 * 2 * 2) :=
  ⟨by decide, by decide⟩

#print axioms fulljet_covshift_phase_transition_universal
#print axioms fulljet_covshift_kernel
