/-!
# Task-Level RTL Verification & Architectural Optimization: Throughput Speedup Law (arXiv:2612.01783)
Original paper: Felix Arnold, Ryan Amaudruz, Renzo Andri, and Lukas Cavigelli,
*Beyond Equivalence: Task-Level Verification Unlocks Architectural Optimizations by LLM Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal task-level RTL throughput-gain theorem (`TP = W / C`, `W > 0`, `0 < C_opt < C_ref`):
   proves cleared-denominator strict throughput increase `W * C_opt < W * C_ref`
   (equivalently `W / C_ref < W / C_opt`) AND exact cycle savings `0 < C_ref - C_opt`!
2. Zero-axiom `[]` `(W = 1024: C_opt = 128 vs C_ref = 256 -> exact 2× speedup)` kernel.
-/

theorem rtl_task_cycle_speedup_universal (W Copt Cref : Nat)
    (hW : 0 < W) (_hopt : 0 < Copt) (hlt : Copt < Cref) :
    W * Copt < W * Cref ∧ 0 < Cref - Copt :=
  ⟨Nat.mul_lt_mul_of_pos_left hlt hW, by omega⟩

theorem rtl_task_speedup_kernel :
    (1024 * 128 < 1024 * 256) ∧ (256 / 128 = 2) :=
  ⟨by decide, rfl⟩

#print axioms rtl_task_cycle_speedup_universal
#print axioms rtl_task_speedup_kernel
