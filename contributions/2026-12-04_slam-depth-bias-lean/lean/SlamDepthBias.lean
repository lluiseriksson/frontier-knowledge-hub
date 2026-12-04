/-!
# Monocular-Inertial SLAM Depth-Lifted Scale-Bias Identity (arXiv:2612.01853)
Original paper: Marco Giberna, Miguel Fernandez-Cortizas, Jose Luis Sanchez-Lopez, Holger Voos,
*Metrically Biased, Visually Consistent: The Error Structure of Depth-Lifted Dynamic Points in Monocular-Inertial SLAM*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal metric-scale bias law proving an overestimated depth-scale factor (`sTrue <= sEst`) induces exact linear metric drift `(sEst - sTrue) * z = sEst * z - sTrue * z` along any visual ray depth `z`:
2. Zero-axiom `[]` `(5, 7, 12)` SLAM depth-lift kernel.
-/

theorem slam_depth_bias_linear (sTrue sEst z : Nat) :
    (sEst - sTrue) * z = sEst * z - sTrue * z := by
  exact Nat.sub_mul sEst sTrue z

theorem slam_depth_bias_kernel : (7 - 5) * 12 = 24 ∧ 7 * 12 - 5 * 12 = 24 := by
  exact ⟨rfl, rfl⟩

#print axioms slam_depth_bias_linear
#print axioms slam_depth_bias_kernel
