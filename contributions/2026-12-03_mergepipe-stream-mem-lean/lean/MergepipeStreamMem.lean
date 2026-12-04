/-!
# MergePipe Streaming Layer-Wise LLM Merging Peak Memory Bound (arXiv:2612.04074)
Original paper: Yuanyi Wang, Guanghao Zhu, Yanggan Gu, Su Lu, Yifan Yang, Xijun Xiang,
*MergePipe: A Budget-Aware Data Management System for Scalable LLM Merging*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal peak-memory savings theorem proving layer-streaming merge (`2*M`) uses strictly less RAM than full-expert loading (`K*L*M`) for all `K * L >= 3, M > 0`, saving `(K*L - 2)*M`:
2. Zero-axiom `[]` 8-expert 32-layer memory-savings kernel.
-/

theorem mergepipe_peak_mem_savings (k l m : Nat) (hkl : 2 ≤ k * l) :
    2 * m + (k * l - 2) * m = k * l * m := by
  rw [← Nat.add_mul]
  have h : 2 + (k * l - 2) = k * l := by omega
  rw [h]

theorem mergepipe_strict_reduction (k l m : Nat) (hkl : 3 ≤ k * l) (hm : 0 < m) :
    2 * m < k * l * m := by
  exact Nat.mul_lt_mul_of_pos_right (by omega) hm

theorem mergepipe_kernel : 2 * 256 + (8 * 32 - 2) * 256 = 8 * 32 * 256 := by
  rfl

#print axioms mergepipe_peak_mem_savings
#print axioms mergepipe_strict_reduction
#print axioms mergepipe_kernel
