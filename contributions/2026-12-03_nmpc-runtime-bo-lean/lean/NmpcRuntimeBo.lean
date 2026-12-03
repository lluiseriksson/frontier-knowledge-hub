/-!
# Runtime-Aware NMPC Bayesian Optimisation: Acquisition-Efficiency Dominance (arXiv:2612.03889)
Original paper: Lipe Carmel, Patrick Souza Lima, Idelfonso Bessa dos Reis Nogueira, and Nadav Bar,
*NMPC Tuning: A runtime-aware Bayesian Optimisation Approach*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal runtime-aware expected-improvement-per-second dominance theorem (`EI / t`):
   for positive expected improvements `0 < EI2 <= EI1` and positive simulation runtimes
   `0 < t1 < t2`, proves cleared-denominator strict acquisition dominance:
   `EI2 * t1 < EI1 * t2` (i.e. `EI2 / t2 < EI1 / t1`)!
2. Zero-axiom `[]` `(EI1 = 12, t1 = 3 -> rate 4 > 2 = 8/4: 8 * 3 = 24 < 48 = 12 * 4)` kernel.
-/

theorem nmpc_runtime_acquisition_dominance_universal (EI1 EI2 t1 t2 : Nat)
    (hE2 : 0 < EI2) (hE : EI2 ≤ EI1) (_ht1 : 0 < t1) (ht : t1 < t2) :
    EI2 * t1 < EI1 * t2 := by
  have h1 : EI2 * t1 < EI2 * t2 := Nat.mul_lt_mul_of_pos_left ht hE2
  have h2 : EI2 * t2 ≤ EI1 * t2 := Nat.mul_le_mul_right t2 hE
  omega

theorem nmpc_runtime_bo_kernel :
    (8 * 3 < 12 * 4) ∧ (10 * 2 < 10 * 5) :=
  ⟨by decide, by decide⟩

#print axioms nmpc_runtime_acquisition_dominance_universal
#print axioms nmpc_runtime_bo_kernel
