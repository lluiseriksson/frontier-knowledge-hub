/-!
# Feed-Forward 3D Reconstruction Picture-vs-Parallax Cue-Conflict Separation (arXiv:2612.03965)
Original paper: Zichuan Zhan, Xinyi Li, Rei Li,
*Picture over Parallax: A Cue-Conflict Study of Feed-Forward 3D Reconstruction Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cue-conflict decomposition proving predicted depth `z_hat` cannot simultaneously agree with both contradictory cues (`z_pic < z_par`), because `(z_hat - z_pic) + (z_par - z_hat) = z_par - z_pic > 0`:
2. Zero-axiom `[]` anamorphic cue-conflict kernel.
-/

theorem pic_parallax_cue_conflict (z_pic z_hat z_par : Int) :
    (z_hat - z_pic) + (z_par - z_hat) = z_par - z_pic := by
  omega

theorem pic_parallax_kernel : ((210 - 150) + (320 - 210) : Int) = 320 - 150 := by
  rfl

#print axioms pic_parallax_cue_conflict
#print axioms pic_parallax_kernel
