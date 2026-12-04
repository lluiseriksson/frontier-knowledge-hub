/-!
# Counterfactual Dual Reallocation Multimodal Imbalance-Gap Contraction (arXiv:2612.05437)
Original paper: Siqi Lu, Yongbin Zheng, Jianhang Yao, Wanying Xu, Jiansong Yang, Yanhong Sheng, Shengjian Bai,
*Breaking the Feedback Loop: Counterfactual Dual Reallocation for Multimodal Imbalanced Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Budget-Preserving Imbalance Contraction proving transferring `d >= 1` gradient weight (`w2 + 2 * d <= w1`) from dominant modality `w1` to suppressed modality `w2` strictly preserves total budget `(w1 - d) + (w2 + d) = w1 + w2` and shrinks modality gap `(w1 - d) - (w2 + d) < w1 - w2`:
2. Zero-axiom `[]` `(w1 = 80, w2 = 20, d = 20 -> 60, 40)` dual-reallocation kernel.
-/

theorem cf_dual_imb_mm (w1 w2 d : Nat) (hDom : w2 + 2 * d ≤ w1) (hPos : 1 ≤ d) :
    (w1 - d) + (w2 + d) = w1 + w2 ∧ (w1 - d) - (w2 + d) < w1 - w2 := by
  exact ⟨by omega, by omega⟩

theorem cf_dual_kernel : (80 - 20) + (20 + 20) = 80 + 20 ∧ (80 - 20) - (20 + 20) < 80 - 20 := by
  exact ⟨rfl, by decide⟩

#print axioms cf_dual_imb_mm
#print axioms cf_dual_kernel
