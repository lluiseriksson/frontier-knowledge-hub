/-!
# StreamViT-Prune Causal Inside-ViT Token-Reduction Compute Bound (arXiv:2612.05508)
Original paper: Jialong Xue, Junhao Du, Xuan Huang, Guo Lu,
*StreamViT-Prune: Causal Token Reduction Inside Vision Transformers for Efficient Streaming Video-LLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Causal-ViT Pruning Savings proving dropping `nDrop >= 1` redundant streaming patch tokens (`nKeep + nDrop = nFull`) across `nLayers >= 1` remaining ViT blocks strictly lowers attention work `nLayers * (nKeep * nKeep) < nLayers * (nFull * nFull)`:
2. Zero-axiom `[]` `(nKeep = 96, nDrop = 160, nFull = 256, nLayers = 12)` StreamViT-Prune kernel.
-/

theorem streamvit_prune (nKeep nDrop nFull nLayers : Nat)
    (hPart : nKeep + nDrop = nFull) (hDr : 1 ≤ nDrop) (hL : 1 ≤ nLayers) :
    nKeep * nKeep < nFull * nFull ∧
    nLayers * (nKeep * nKeep) < nLayers * (nFull * nFull) := by
  have hLt : nKeep < nFull := by omega
  have h1 : nKeep * nKeep ≤ nKeep * nFull := Nat.mul_le_mul_left nKeep (by omega)
  have h2 : nKeep * nFull < nFull * nFull := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  have hSq : nKeep * nKeep < nFull * nFull := Nat.lt_of_le_of_lt h1 h2
  have hMul : nLayers * (nKeep * nKeep) < nLayers * (nFull * nFull) :=
    Nat.mul_lt_mul_of_pos_left hSq (by omega)
  exact ⟨hSq, hMul⟩

theorem streamvit_kernel : 12 * (96 * 96) < 12 * (256 * 256) := by
  decide

#print axioms streamvit_prune
#print axioms streamvit_kernel
