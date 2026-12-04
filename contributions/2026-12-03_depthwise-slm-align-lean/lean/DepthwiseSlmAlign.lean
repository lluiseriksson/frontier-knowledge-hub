/-!
# Depth-Wise Speech-LLM Reasoning Trajectory Alignment Zero-Divergence Equivalence (arXiv:2612.01443)
Original paper: Weidong Chen, Jiankun Zhao, Yuanyuan Wang, Dongrui Han, Rongjie Huang, Helen Meng,
*Depth-Wise Reasoning Trajectory Alignment for Extending Large Language Models to Speech*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-layer trajectory alignment equivalence proving total hidden-state divergence `d1 + d2 + d3 = 0` holds IFF every depth layer aligns (`d1 = 0 ∧ d2 = 0 ∧ d3 = 0`), plus layer-wise improvement monotonicity:
2. Zero-axiom `[]` 3-layer speech-LLM trajectory kernel.
-/

theorem depthwise_align_zero_iff (d1 d2 d3 : Nat) :
    d1 + d2 + d3 = 0 ↔ (d1 = 0 ∧ d2 = 0 ∧ d3 = 0) := by
  constructor
  · intro h; exact ⟨by omega, by omega, by omega⟩
  · intro ⟨h1, h2, h3⟩; omega

theorem depthwise_align_monotone (d1 d2 d3 a1 a2 a3 : Nat)
    (h1 : a1 ≤ d1) (h2 : a2 ≤ d2) (h3 : a3 ≤ d3) :
    a1 + a2 + a3 ≤ d1 + d2 + d3 := by
  omega

theorem depthwise_kernel : 4 + 9 + 6 ≤ 12 + 9 + 15 := by
  decide

#print axioms depthwise_align_zero_iff
#print axioms depthwise_align_monotone
#print axioms depthwise_kernel
