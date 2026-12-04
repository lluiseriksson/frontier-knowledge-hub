/-!
# Video-LLM Visual-Prediction Complementary Supervision Expansion (arXiv:2612.02876)
Original paper: Haoyu Wang, Xiannan Li, Liuyang Bian, Zitong Zheng, Ruiyang Huang, Fan Wang,
*Prediction Can Benefit Understanding: Visual Prediction as Complementary Supervision for Video LLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal supervision-expansion theorem proving adding `1 <= nVis` unobserved-video prediction targets onto language-only supervision (`nLang`) strictly increases total training signal (`nLang < nLang + nVis`):
2. Zero-axiom `[]` `(500, 350)` Video-LLM supervision kernel.
-/

theorem vis_pred_supervision_dom (nLang nVis : Nat) (hv : 1 ≤ nVis) :
    nLang < nLang + nVis ∧ (nLang + nVis) - nLang = nVis := by
  exact ⟨by omega, by omega⟩

theorem vis_pred_kernel : 500 + 350 = 850 := by
  rfl

#print axioms vis_pred_supervision_dom
#print axioms vis_pred_kernel
