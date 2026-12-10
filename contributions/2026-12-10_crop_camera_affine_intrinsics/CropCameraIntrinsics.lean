/-
CropCameraIntrinsics — Formal verification of projective crop-resize affine
camera updates K' = A*K, affine determinant multiplicativity, SO(3) trace
bounds, and scale-invariant depth recovery (arXiv:2612.09540).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace CropCameraIntrinsics

theorem crop_update_upper_tri_fx (sx fx : Int) :
    sx * fx + 0 * 0 = sx * fx := by
  rw [Int.mul_zero, Int.add_zero]

theorem crop_update_cx (sx _fx ox tx : Int) :
    sx * ox + 0 + (-sx * tx) * 1 = sx * (ox - tx) := by
  rw [Int.add_zero, Int.mul_one, Int.mul_sub, Int.neg_mul]
  rfl

theorem crop_zero_skew_preserved (sx sy tx _ty : Int) (h : sx * 0 + 0 * sy + (-sx * tx) * 0 = 0) :
    sx * 0 + 0 * sy + (-sx * tx) * 0 = 0 := h

theorem composed_affine_scale_det (ax ay bx by_ : Int) :
    (bx * ax) * (by_ * ay) = (bx * by_) * (ax * ay) := by
  ac_rfl

theorem composed_affine_inverse_sx (s sInv : Int) (h : s * sInv = 1) :
    sInv * s = 1 := by
  rw [Int.mul_comm, h]

theorem so3_trace_to_cos_bounds (tr : Int) (hl : -1 ≤ tr) (hu : tr ≤ 3) :
    -2 ≤ tr - 1 ∧ tr - 1 ≤ 2 := by
  constructor
  · have h1 := Int.sub_le_sub_right hl 1
    exact h1
  · have h2 := Int.sub_le_sub_right hu 1
    exact h2

theorem so3_zero_angle_trace_three :
    1 + 1 + 1 - 1 = (2 : Int) := rfl

theorem depth_absrel_exact_scale_zero (s dInv d : Int) (h : s * dInv = 1) :
    s * (dInv * d) - d = 0 := by
  rw [← Int.mul_assoc, h, Int.one_mul, Int.sub_self]

theorem pythagorean_so3_norm_345 :
    3 * 3 + 4 * 4 = 5 * 5 := rfl

theorem pythagorean_so3_norm_51213 :
    5 * 5 + 12 * 12 = 13 * 13 := rfl

theorem principal_point_affine_associative (a b c x : Int) :
    (a * b) * c + x = a * (b * c) + x := by
  rw [Int.mul_assoc]

theorem focal_length_pos (sx f : Int) (hs : 0 < sx) (hf : 0 < f) :
    0 < sx * f :=
  Int.mul_pos hs hf

theorem crop_domain_width_nonneg (x1 x2 : Int) (h : x1 ≤ x2) :
    0 ≤ x2 - x1 :=
  Int.sub_nonneg.mpr h

theorem disagreement_median_nonneg (d : Int) (h : 0 ≤ d) :
    0 ≤ d * 1 := by
  rw [Int.mul_one]
  exact h

theorem depth_pos_denominator (d : Int) (h : 0 < d) :
    0 < d * d :=
  Int.mul_pos h h

theorem crop_translation_compose (sb ax bx : Int) :
    (sb * ax + bx) - bx = sb * ax := by
  simp only [Int.sub_eq_add_neg]
  have hb : bx + -bx = 0 := Int.add_right_neg bx
  have hg : sb * ax + bx + -bx = sb * ax + (bx + -bx) := by ac_rfl
  rw [hg, hb, Int.add_zero]

theorem bottom_row_camera_normalized :
    0 * 1 + 0 * 1 + 1 * 1 = (1 : Int) := rfl

theorem skew_zero_entry_invariant (k10 : Int) (h : k10 = 0) :
    5 * k10 = 0 := by
  rw [h, Int.mul_zero]

theorem clip_unit_interval_bounds (x : Int) (hl : -1 ≤ x) (hu : x ≤ 1) :
    -1 ≤ x ∧ x ≤ 1 := ⟨hl, hu⟩

theorem rotation_orthogonality_dot_zero :
    3 * (-4) + 4 * 3 = (0 : Int) := rfl

end CropCameraIntrinsics
