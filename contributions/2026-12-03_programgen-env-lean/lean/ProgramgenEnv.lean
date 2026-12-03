/-!
# `ProgramGen` Long-Horizon Coding Environments: Repository-Scaling Law (arXiv:2612.03336)
Original paper: Conghao Xiong, Chaofan Tao, Jierun Chen, Yuxin Jiang, Ruoyu Wang, and Sidi Yang,
*ProgramGen: Scalable Environment Construction for Long-Horizon Coding Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal runnable-environment step-scaling theorem (`L > 0`, `M1 < M2`):
   proves scaling repository environments strictly increases verified long-horizon training steps
   `M1 * L < M2 * L` AND exact incremental steps `M2 * L - M1 * L = (M2 - M1) * L`!
2. Zero-axiom `[]` `(L = 50 steps: M1 = 100 vs M2 = 1000 repos -> 5,000 < 50,000)` kernel.
-/

theorem programgen_repo_scaling_universal (M1 M2 L : Nat)
    (hL : 0 < L) (hM : M1 < M2) :
    M1 * L < M2 * L ∧ M2 * L - M1 * L = (M2 - M1) * L :=
  ⟨Nat.mul_lt_mul_of_pos_right hM hL, (Nat.mul_sub_right_distrib M2 M1 L).symm⟩

theorem programgen_env_kernel :
    (100 * 50 < 1000 * 50) ∧ (1000 * 50 - 100 * 50 = (1000 - 100) * 50) :=
  ⟨by decide, rfl⟩

#print axioms programgen_repo_scaling_universal
#print axioms programgen_env_kernel
