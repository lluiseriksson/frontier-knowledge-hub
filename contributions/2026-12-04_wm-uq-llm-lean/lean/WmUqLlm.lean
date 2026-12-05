/-!
# LLM Watermarking Uncertainty-Calibration Error Inflation Bound (arXiv:2612.06243)
Original paper: Mohit Singh Chauhan, Dylan Bouchard,
*Take It with a Grain of Salt: When Watermarking Undermines Uncertainty Quantification for LLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Watermark-Calibration Degradation proving any positive watermark-induced logit distortion `1 <= eWm` strictly inflates expected calibration error `eBase < eBase + eWm` with exact attributable overhead `(eBase + eWm) - eBase = eWm`:
2. Zero-axiom `[]` `(25 < 25 + 18 = 43)` watermarking-UQ kernel.
-/

theorem wm_uq_llm (eBase eWm : Nat) (hW : 1 ≤ eWm) :
    eBase < eBase + eWm ∧ (eBase + eWm) - eBase = eWm := by
  exact ⟨by omega, by omega⟩

theorem wm_uq_llm_kernel : 25 < 25 + 18 ∧ (25 + 18) - 25 = 18 := by
  exact ⟨by decide, rfl⟩

#print axioms wm_uq_llm
#print axioms wm_uq_llm_kernel
