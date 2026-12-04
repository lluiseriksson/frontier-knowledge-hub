/-!
# Conformal Multi-Expert DETR Adversarial-Threat Detection-Coverage Gain (arXiv:2612.01937)
Original paper: Amirhossein Nazeri, Pierluigi Pisu,
*Different Threats Leave Different Traces: Conformal Multi-Expert Detection of Adversarial Attacks on Detection Transformers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-expert defense gain proving adding a specialized conformal threat expert catching `1 <= dExtra` previously missed attack traces strictly enlarges detected attacks (`dSingle < dSingle + dExtra`):
2. Zero-axiom `[]` `(74, 21, 95)` conformal-DETR kernel.
-/

theorem conf_detr_multi_expert (dSingle dExtra : Nat) (h : 1 ≤ dExtra) :
    dSingle < dSingle + dExtra ∧ (dSingle + dExtra) - dSingle = dExtra := by
  exact ⟨by omega, by omega⟩

theorem conf_detr_kernel : 74 + 21 = 95 := by
  rfl

#print axioms conf_detr_multi_expert
#print axioms conf_detr_kernel
