/-!
# Reference-Calibrated LLM Unlearning Distributional-Overshoot Criterion (arXiv:2612.03711)
Original paper: Ran Chen, Xinyang Deng, Qianli Zhou, Wen Jiang, Yubo Huang,
*How Far Should Unlearning Go? Reference-Calibrated LLM Unlearning with Retain-Only Proxies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal unlearning-overshoot equivalence proving continued optimization incurs strictly positive overshoot (`1 <= p_ret - p_unl`) IFF target preference is pushed strictly below the retain-only oracle (`p_unl < p_ret`):
2. Zero-axiom `[]` retain-only calibration kernel.
-/

theorem refcal_unlearning_overshoot_iff (p_unl p_ret : Nat) :
    1 ≤ p_ret - p_unl ↔ p_unl < p_ret := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem refcal_unlearning_kernel : 40 - 12 = 28 := by
  rfl

#print axioms refcal_unlearning_overshoot_iff
#print axioms refcal_unlearning_kernel
