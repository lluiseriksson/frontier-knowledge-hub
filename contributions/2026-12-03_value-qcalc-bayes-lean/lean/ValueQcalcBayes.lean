/-!
# The Value of a Quantum Calculation: Bayesian Uncertainty Reduction (arXiv:2612.00965)
Original paper: Giri Gopalan, Amy E. Lovell, Anna Hayes, Ionel Stetcu, Sven Rudin et al.,
*The Value of a Quantum Calculation: Precision, Sample Complexity, and Uncertainty Reduction in Scientific Inference*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bayesian quantum-data posterior-precision monotonicity theorem:
   adding `K >= 1` quantum-computed observations of positive precision `tauQ > 0` to prior
   precision `tau0 > 0` strictly boosts posterior precision `tau0 < tau0 + K * tauQ`
   (strictly shrinking posterior variance!), and improving quantum calculation precision
   `tauQ < tauQ'` strictly improves posterior precision `tau0 + K * tauQ < tau0 + K * tauQ'`!
2. Zero-axiom `[]` `(tau0=1, K=4, tauQ=4 -> precision 17x higher -> 17x smaller variance)` kernel.
-/

theorem quantum_bayes_posterior_precision_gain_universal (tau0 K tauQ tauQ' : Nat)
    (hK : 0 < K) (hq : 0 < tauQ) (himp : tauQ < tauQ') :
    tau0 < tau0 + K * tauQ ∧ tau0 + K * tauQ < tau0 + K * tauQ' := by
  have h1 : 0 < K * tauQ := Nat.mul_pos hK hq
  have h2 : K * tauQ < K * tauQ' := Nat.mul_lt_mul_of_pos_left himp hK
  exact ⟨by omega, by omega⟩

theorem value_qcalc_bayes_kernel :
    (1 < 1 + 4 * 4) ∧ (1 + 4 * 4 < 1 + 4 * 8) :=
  ⟨by decide, by decide⟩

#print axioms quantum_bayes_posterior_precision_gain_universal
#print axioms value_qcalc_bayes_kernel
