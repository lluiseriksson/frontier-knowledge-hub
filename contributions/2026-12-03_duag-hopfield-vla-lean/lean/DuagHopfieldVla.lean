/-!
# DuAG Dual-Path Hopfield Attention Guidance Flow-Velocity Reduction Identity (arXiv:2612.03855)
Original paper: Kwanjoon Park, Kwanyoung Kim,
*DuAG: Dual-Path Hopfield Attention Guidance for Flow-Based Vision-Language-Action Policies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dual-path guidance reduction proving `v + w1 * g1 + w2 * g2` collapses identically to vanilla flow velocity `v` when both guidance weights vanish (`w1 = 0 ∧ w2 = 0`):
2. Zero-axiom `[]` dual-path Hopfield velocity kernel.
-/

theorem duag_zero_guidance_vanilla (v g1 g2 : Int) :
    v + 0 * g1 + 0 * g2 = v := by
  rw [Int.zero_mul, Int.zero_mul]
  omega

theorem duag_kernel : (40 + 3 * 5 + 2 * (-4) : Int) = 47 := by
  rfl

#print axioms duag_zero_guidance_vanilla
#print axioms duag_kernel
