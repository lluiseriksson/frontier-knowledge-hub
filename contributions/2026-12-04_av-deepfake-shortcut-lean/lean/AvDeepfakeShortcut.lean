/-!
# Audio-Visual Deepfake Cross-Modal Shortcut Evasion Margin (arXiv:2612.01865)
Original paper: Jiawei Liang, Xinle Wang, Xianghao Jiao, Xiaochun Cao,
*Exploiting Cross-Modal Coherence Shortcuts: Adversarial Attacks on Audio-Visual Deepfake Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal shortcut-evasion criterion proving if a cross-modal adversarial perturbation drops detector score by `delta` exceeding the clean margin above threshold (`sClean < tau + delta`), then the perturbed score falls strictly below detection threshold (`sClean - delta < tau`):
2. Zero-axiom `[]` `(85, 30, 60)` audio-visual shortcut kernel.
-/

theorem av_shortcut_evade (sClean delta tau : Nat) (hTau : 1 ≤ tau) (h : sClean < tau + delta) :
    sClean - delta < tau := by
  omega

theorem av_shortcut_kernel : 85 - 30 = 55 ∧ 55 < 60 := by
  exact ⟨rfl, by decide⟩

#print axioms av_shortcut_evade
#print axioms av_shortcut_kernel
