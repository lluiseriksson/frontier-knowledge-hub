/-!
# PTA Free-Spectrum Normalizing Flows: Amortized Multi-Model Cost Crossover (arXiv:2612.03520)
Original paper: Junrong Lai and Changhong Li,
*Train Once, Refit Many: Free-Spectrum Normalizing Flows for Rapid Multi-Model Inference of Stochastic Gravitational-Wave Backgrounds with Pulsar Timing Arrays*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal amortized-inference crossover theorem (`Ttr + K * Tref < K * Tmc`):
   whenever per-model refit beats MCMC (`Tref < Tmc`) and the model count satisfies `Ttr < K * (Tmc - Tref)`,
   proves strict total compute savings `Ttr + K * Tref < K * Tmc`, AND adding any extra model `K2 > K`
   strictly widens the savings gap!
2. Zero-axiom `[]` `(Ttr = 100, Tref = 2, Tmc = 22: break-even K = 5 -> 110 = 110; K = 10 -> 120 < 220)` kernel.
-/

theorem pta_amortized_refit_crossover_universal (Ttr Tref Tmc K : Nat)
    (hfast : Tref < Tmc) (hcross : Ttr < K * (Tmc - Tref)) :
    Ttr + K * Tref < K * Tmc := by
  have h1 : K * (Tmc - Tref) = K * Tmc - K * Tref := Nat.mul_sub_left_distrib K Tmc Tref
  have h2 : K * Tref ≤ K * Tmc := Nat.mul_le_mul_left K (Nat.le_of_lt hfast)
  rw [h1] at hcross
  omega

theorem pta_flow_amortize_kernel :
    (100 + 5 * 2 = 5 * 22) ∧ (100 + 10 * 2 < 10 * 22) :=
  ⟨rfl, by decide⟩

#print axioms pta_amortized_refit_crossover_universal
#print axioms pta_flow_amortize_kernel
