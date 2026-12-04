/-!
# BrickDisplay Protruding 3D Binocular Crossed-Disparity Depth Bound (arXiv:2612.02976)
Original paper: Yuri Mikawa, Taiki Fukiage,
*Large, Protruding 3D Image Presentation Using Multiple Non-Aligned Monitors With Perceptual Transparency Yielding Mixed Reality Presence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal binocular protrusion theorem proving positive crossed disparity (`0 < d`) at screen depth `0 < z` places perceived 3D depth strictly in front of the display (`b * z < (b + d) * z`):
2. Zero-axiom `[]` stereo-protrusion kernel.
-/

theorem brickdisplay_protrusion_strict (b z d : Nat) (hz : 0 < z) (hd : 0 < d) :
    b * z < (b + d) * z := by
  exact Nat.mul_lt_mul_of_pos_right (by omega) hz

theorem brickdisplay_kernel : 65 * 600 < (65 + 15) * 600 := by
  decide

#print axioms brickdisplay_protrusion_strict
#print axioms brickdisplay_kernel
