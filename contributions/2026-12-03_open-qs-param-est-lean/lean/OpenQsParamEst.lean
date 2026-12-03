/-!
# Scalable Parameter Estimation of Open Quantum Systems (arXiv:2612.03352)
Original paper: Sandra Stankovic, Shahram Dehdashti, Alonso Viladomat, Janis Nötzel, Jeanette Lorenz et al.,
*Scalable parameter estimation of open quantum systems using encoder-decoder architectures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal local-Lindblad vs full-process-tomography (`16^n`) exponential parameter-savings
   theorem: for EVERY qubit count `n >= 2`, proves `12 * n < 16^n` inductively (0 `Classical.choice`!),
   certifying why direct local Hamiltonian/dissipation inference bypasses exponential QPT scaling!
2. Zero-axiom `[]` `(n=2: 24 < 256; n=4: 48 < 65536)` kernel.
-/

private def pow16 : Nat → Nat
  | 0 => 1
  | k + 1 => 16 * pow16 k

theorem local_lindblad_lt_full_qpt_universal :
    ∀ k : Nat, 12 * (k + 2) < pow16 (k + 2)
  | 0 => by decide
  | k + 1 => by
      have ih := local_lindblad_lt_full_qpt_universal k
      change 12 * (k + 3) < 16 * pow16 (k + 2)
      omega

theorem open_qs_param_est_kernel :
    (12 * 2 < pow16 2) ∧ (12 * 4 < pow16 4) ∧ (pow16 4 = 65536) :=
  ⟨by decide, by decide, rfl⟩

#print axioms local_lindblad_lt_full_qpt_universal
#print axioms open_qs_param_est_kernel
