/-!
# JPT-Pruner Joint Patch-Token Pruning Quadratic Attention-Savings Bound (arXiv:2612.05108)
Original paper: Zhengxin Li, Chongzhen Tian, Hui Yuan, Longyue Qian, Tao Zhou, Jinglin Zhang,
*JPT-Pruner: Joint Patch-Token Pruning for Vision-Language-Action Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Joint-Pruning Quadratic Savings proving pruning `nPrune >= 1` visual-patch and language tokens (`nKeep + nPrune = nFull`) strictly lowers quadratic self-attention cost `nKeep * nKeep < nFull * nFull`:
2. Zero-axiom `[]` `(128, 128, 256)` JPT-Pruner quadratic kernel.
-/

theorem jpt_pruner_vla (nKeep nPrune nFull : Nat)
    (hPart : nKeep + nPrune = nFull) (hPr : 1 ≤ nPrune) :
    nKeep < nFull ∧ nKeep * nKeep < nFull * nFull := by
  have hLt : nKeep < nFull := by omega
  have h1 : nKeep * nKeep ≤ nKeep * nFull := Nat.mul_le_mul_left nKeep (by omega)
  have h2 : nKeep * nFull < nFull * nFull := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  exact ⟨hLt, Nat.lt_of_le_of_lt h1 h2⟩

theorem jpt_pruner_kernel : 128 + 128 = 256 ∧ 128 * 128 < 256 * 256 := by
  exact ⟨rfl, by decide⟩

#print axioms jpt_pruner_vla
#print axioms jpt_pruner_kernel
