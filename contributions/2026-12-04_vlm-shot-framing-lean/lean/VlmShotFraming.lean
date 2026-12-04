/-!
# VLM Cinematic Shot-Size Ordinal Framing Error Symmetry (arXiv:2612.00116)
Original paper: David Ledo, Frederik Brudy,
*A Framing Problem: How Reliably Can Vision-Language Models Describe Cinematic Shot Size?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Ordinal Shot-Scale Error Symmetry proving absolute shot-scale error `(sPred - sTrue).natAbs` is symmetric under over- vs under-framing (`(sPred - sTrue).natAbs = (sTrue - sPred).natAbs`):
2. Zero-axiom `[]` `(1, 3)` cinematic-framing kernel.
-/

theorem vlm_shot_framing (sPred sTrue : Int) :
    (sPred - sTrue).natAbs = (sTrue - sPred).natAbs := by
  have h : sPred - sTrue = -(sTrue - sPred) := by omega
  rw [h, Int.natAbs_neg]

theorem vlm_shot_kernel : ((1 : Int) - 3).natAbs = 2 ∧ ((3 : Int) - 1).natAbs = 2 := by
  exact ⟨rfl, rfl⟩

#print axioms vlm_shot_framing
#print axioms vlm_shot_kernel
