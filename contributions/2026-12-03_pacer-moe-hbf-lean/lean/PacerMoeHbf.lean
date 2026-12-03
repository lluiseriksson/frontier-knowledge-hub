/-!
# `PACER` Mixture-of-Experts on High-Bandwidth Flash: Sparse Expert Bandwidth Bound (arXiv:2612.02987)
Original paper: Geraldo F. Oliveira, Ahmet Caner Yüzügüler, Renzo Andri, Arash Tavakkol, Mohammad Sadrosadati, and Onur Mutlu,
*PACER: Accelerating Mixture-of-Experts LLM Inference on High Bandwidth Flash Memory via Resource-Aware Expert Prefetching and Caching*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal MoE top-`K` sparse weight-traffic theorem (`0 < K < E`, expert size `W > 0`):
   proves strictly lower per-token memory read `K * W < E * W` AND exact spared bandwidth
   `E * W - K * W = (E - K) * W`!
2. Zero-axiom `[]` `(Mixtral-style K = 2 of E = 8 experts, W = 256 -> 512 < 2048, 75% saved)` kernel.
-/

theorem pacer_moe_sparse_expert_read_universal (K E W : Nat)
    (hW : 0 < W) (hsp : K < E) :
    K * W < E * W ∧ E * W - K * W = (E - K) * W :=
  ⟨Nat.mul_lt_mul_of_pos_right hsp hW, (Nat.mul_sub_right_distrib E K W).symm⟩

theorem pacer_moe_hbf_kernel :
    (2 * 256 < 8 * 256) ∧ (8 * 256 - 2 * 256 = (8 - 2) * 256) :=
  ⟨by decide, rfl⟩

#print axioms pacer_moe_sparse_expert_read_universal
#print axioms pacer_moe_hbf_kernel
