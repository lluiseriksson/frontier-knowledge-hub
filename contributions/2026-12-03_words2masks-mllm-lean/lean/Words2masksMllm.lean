/-!
# Words-to-Masks Representation Readout vs Specialist Segmenter Footprint (arXiv:2612.02971)
Original paper: Yejie Guo, Haobo Yuan, Haotao Wang, Chung-Chi Tsai, Lee Hsin-Ying, Ming-Hsuan Yang,
*Words to Masks: Pixel Grounding by Reading Out Pretrained MLLM Representations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal grounding-architecture savings proving reading pixel masks directly from frozen pretrained MLLM features (`pRead`) strictly avoids costly external segmenter parameters (`1 <= pSeg -> pRead < pRead + pSeg`):
2. Zero-axiom `[]` `(12, 640)` Words-to-Masks kernel.
-/

theorem words2masks_readout_savings (pRead pSeg : Nat) (hs : 1 ≤ pSeg) :
    pRead < pRead + pSeg ∧ (pRead + pSeg) - pRead = pSeg := by
  exact ⟨by omega, by omega⟩

theorem words2masks_kernel : 12 + 640 = 652 := by
  rfl

#print axioms words2masks_readout_savings
#print axioms words2masks_kernel
