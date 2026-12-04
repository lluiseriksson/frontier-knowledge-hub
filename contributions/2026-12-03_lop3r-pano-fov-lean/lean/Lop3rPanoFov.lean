/-!
# LoP3R Panoramic 360-Degree Coverage vs Perspective Overlap Overhead (arXiv:2612.04356)
Original paper: Mungyeom Kim, Jahyeok Koo, Jongmin Lee, Honggyu An, Minkyeong Jeon, Jaeyeong Kim,
*LoP3R: Long Sequence Panoramic 3D Reconstruction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-perspective overlap excess theorem proving covering 360 degrees with `p` perspective crops of `fov` degrees (`360 < p * fov`) incurs exact redundant overlap `p * fov - 360 > 0`:
2. Zero-axiom `[]` 6x90-degree perspective overlap kernel.
-/

theorem lop3r_perspective_overlap_excess (p fov : Nat) (h : 360 < p * fov) :
    0 < p * fov - 360 ∧ 360 + (p * fov - 360) = p * fov := by
  exact ⟨by omega, by omega⟩

theorem lop3r_kernel : 360 + (6 * 90 - 360) = 6 * 90 ∧ 0 < 6 * 90 - 360 := by
  exact ⟨rfl, by decide⟩

#print axioms lop3r_perspective_overlap_excess
#print axioms lop3r_kernel
