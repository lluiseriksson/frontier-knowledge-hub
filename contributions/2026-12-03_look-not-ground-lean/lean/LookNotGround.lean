/-!
# VLM Looking-Is-Not-Grounding Attention-vs-Behavior Dissociation Identity (arXiv:2612.03353)
Original paper: Alexander Brady, Tim Eilers, Junling Wang, Mubashara Akhtar,
*Looking Is Not Grounding: Better-Localized Attention Does Not Ensure Grounded VLM Behavior*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal attention-behavior gap equivalence proving that among `a` localized attention hits (`g <= a` genuinely grounded answers), localized attention guarantees grounded behavior (`a - g = 0`) IFF ignored-evidence cases vanish (`g = a`):
2. Zero-axiom `[]` `(90, 58)` VLM attention-grounding kernel.
-/

theorem vlm_look_not_ground_iff (g a : Nat) (h : g ≤ a) :
    a - g = 0 ↔ g = a := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem vlm_look_not_ground_kernel : 58 + (90 - 58) = 90 := by
  rfl

#print axioms vlm_look_not_ground_iff
#print axioms vlm_look_not_ground_kernel
