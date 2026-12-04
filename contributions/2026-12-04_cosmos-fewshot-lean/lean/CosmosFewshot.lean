/-!
# Cosmos Few-Shot Robot Learner Demonstration-Horizon Data Savings (arXiv:2612.05803)
Original paper: Zhuoyang Chen, Jiahang Cao, Hanzhong Guo, Qihao Zheng, Chunfeng Song, Ping Luo, Andrew F. Luo,
*Cosmos as a Few-Shot Robot Learner*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Few-Shot Demo-Frame Reduction proving training on `kFew < nFull` robot trajectories of horizon `H >= 1` strictly lowers interaction frames `kFew * H < nFull * H` with exact saved frames `(nFull - kFew) * H`:
2. Zero-axiom `[]` `(5 * 120 + 95 * 120 = 100 * 120)` Cosmos-fewshot kernel.
-/

theorem cosmos_fewshot (kFew nFull H : Nat) (hK : kFew < nFull) (hH : 1 ≤ H) :
    kFew * H < nFull * H ∧ kFew * H + (nFull - kFew) * H = nFull * H := by
  have h1 : kFew * H < nFull * H := Nat.mul_lt_mul_of_pos_right hK (by omega)
  have h2 : kFew * H + (nFull - kFew) * H = nFull * H := by
    rw [← Nat.add_mul, Nat.add_sub_of_le (Nat.le_of_lt hK)]
  exact ⟨h1, h2⟩

theorem cosmos_fewshot_kernel : 5 * 120 < 100 * 120 ∧ 5 * 120 + (100 - 5) * 120 = 100 * 120 := by
  exact ⟨by decide, rfl⟩

#print axioms cosmos_fewshot
#print axioms cosmos_fewshot_kernel
