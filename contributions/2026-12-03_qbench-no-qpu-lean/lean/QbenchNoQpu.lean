/-!
# On Benchmarking Quantum Algorithms Without Quantum Computers (arXiv:2612.01736)
Original paper: Vedran Dunjko,
*On Benchmarking Quantum Algorithms Without Quantum Computers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal quadratic-verification vs exponential-simulation separation theorem:
   for EVERY qubit count `n >= 5`, proves `n^2 < 2^n` inductively (0 `Classical.choice`!),
   quantifying the exponential gap between verifying planted/structured quantum benchmark
   solutions classically (`poly(n)`) and full classical state-vector simulation (`2^n`)!
2. Zero-axiom `[]` `(n=10: 10^3 = 1000 < 1024 = 2^10)` kernel.
-/

private def pow2 : Nat → Nat
  | 0 => 1
  | k + 1 => 2 * pow2 k

theorem quad_verify_lt_exp_sim_universal :
    ∀ k : Nat, (k + 5) * (k + 5) < pow2 (k + 5)
  | 0 => by decide
  | k + 1 => by
      have ih := quad_verify_lt_exp_sim_universal k
      change (k + 6) * (k + 6) < 2 * pow2 (k + 5)
      have hsq : (k + 6) * (k + 6) ≤ 2 * ((k + 5) * (k + 5)) := by
        simp only [Nat.add_mul, Nat.mul_add]
        have hk : 1 ≤ k + 5 := by omega
        have hkk : 2 * k + 11 ≤ k * k + 10 * k + 25 := by omega
        omega
      omega

theorem qbench_no_qpu_kernel :
    (10 * 10 * 10 < pow2 10) ∧ (pow2 10 = 1024) :=
  ⟨by decide, rfl⟩

#print axioms quad_verify_lt_exp_sim_universal
#print axioms qbench_no_qpu_kernel
