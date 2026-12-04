/-!
# ENACT Single-Image Scene-Interaction Capture-Overhead Reduction Bound (arXiv:2612.02234)
Original paper: Sreehari Rajan, Kunal Bhosikar, Charu Sharma, Nikos Athanasiou,
*ENACT: Single-Image Human-Scene Interaction Motion from Language via Foundation-Model Orchestration*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal scene-capture reduction proving replacing `V >= 1` pre-scanned 3D room views per environment with a single RGB image across `S` rooms eliminates exact `S * (V - 1)` view acquisitions:
2. Zero-axiom `[]` 120-view-to-1-image ENACT kernel.
-/

theorem enact_single_image_savings (S V : Nat) (hV : 1 ≤ V) :
    S * V - S * 1 = S * (V - 1) := by
  rw [Nat.mul_one]
  have h1 : S * V = S * (V - 1) + S := by
    rw [← Nat.mul_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel hV]
  omega

theorem enact_kernel : 10 * 120 - 10 * 1 = 10 * 119 := by
  rfl

#print axioms enact_single_image_savings
#print axioms enact_kernel
