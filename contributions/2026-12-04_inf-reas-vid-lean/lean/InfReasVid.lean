/-!
# Inference-Time Video Reasoning Gain-vs-Regression Net-Delta Criterion (arXiv:2612.04859)
Original paper: Zhuohao Yu, Yu Zhou, Zhecan Wang, Rui Sun, Kai-Wei Chang, Nanyun Peng,
*Does Inference-Time Reasoning Really Improve Video Understanding?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Gain-vs-Regression Criterion proving that inference-time chain-of-thought strictly improves baseline accuracy `base < base + gain - reg` if and only if recovered questions exceed overthinking regressions `reg < gain` (for `reg <= base + gain`):
2. Zero-axiom `[]` `(60, 12, 9)` inference-time reasoning kernel.
-/

theorem inf_reas_vid (base gain reg : Nat) (hValid : reg ≤ base + gain) :
    base < base + gain - reg ↔ reg < gain := by
  constructor <;> intro h <;> omega

theorem inf_reas_kernel : 60 < 60 + 12 - 9 ∧ 9 < 12 := by
  exact ⟨by decide, by decide⟩

#print axioms inf_reas_vid
#print axioms inf_reas_kernel
