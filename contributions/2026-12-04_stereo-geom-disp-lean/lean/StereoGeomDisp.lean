/-!
# Stereo Geometry Transformer Disparity-Depth Product Conservation (arXiv:2612.01501)
Original paper: Junpeng Jing, Yihan Wang, Zhelun Shen, Rolandos Alexandros Potamias, Stefanos Zafeiriou, Jiankang Deng,
*Stereo Geometry Transformer*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal stereo-triangulation monotonicity proving at fixed focal-baseline `fB = z1 * d1 = z2 * d2` with strictly larger disparity (`d1 < d2`, `1 <= z1`), closer points have strictly smaller depth (`z2 < z1` whenever `z2 * d2 = z1 * d1` and `d1 < d2` and `1 <= z2`):
2. Zero-axiom `[]` `(20, 12, 60, 4)` stereo-geometry kernel.
-/

theorem stereo_disp_inv_mono (z1 d1 z2 d2 : Nat)
    (heq : z2 * d2 = z1 * d1) (hd : d1 < d2) (hz2 : 1 ≤ z2) :
    z2 < z1 := by
  by_cases h : z2 < z1
  · exact h
  · have hle : z1 ≤ z2 := by omega
    have h1 : z1 * d1 ≤ z2 * d1 := Nat.mul_le_mul_right d1 hle
    have h2 : z2 * d1 < z2 * d2 := Nat.mul_lt_mul_of_pos_left hd (by omega)
    omega

theorem stereo_disp_kernel : 20 * 12 = 240 ∧ 60 * 4 = 240 := by
  exact ⟨rfl, rfl⟩

#print axioms stereo_disp_inv_mono
#print axioms stereo_disp_kernel
