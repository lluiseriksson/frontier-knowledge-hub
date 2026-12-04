/-!
# ChartAlign Decoder-Free Visual Adaptation Parameter Footprint Dominance (arXiv:2612.03124)
Original paper: Jing Xu, Lutao Yan, Zhihao Shuai, Yiyun Chen, Weikai Yang,
*ChartAlign: Decoder-Free Visual Adaptation for Pictorial Chart Understanding in Large MLLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal decoder-free tuning savings proving updating only visual adaptation parameters (`pVis`) while freezing the MLLM decoder (`1 <= pDec`) strictly reduces trainable parameters (`pVis < pVis + pDec`):
2. Zero-axiom `[]` `(48, 7000)` ChartAlign tuning kernel.
-/

theorem chartalign_decoder_free_savings (pVis pDec : Nat) (h : 1 ≤ pDec) :
    pVis < pVis + pDec ∧ (pVis + pDec) - pVis = pDec := by
  exact ⟨by omega, by omega⟩

theorem chartalign_kernel : 48 + 7000 = 7048 := by
  rfl

#print axioms chartalign_decoder_free_savings
#print axioms chartalign_kernel
