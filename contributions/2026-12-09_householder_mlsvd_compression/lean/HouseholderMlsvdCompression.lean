/-
  arXiv:2612.10769 — Householder Reflector Algebra & SVD Rank Clamping Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace HouseholderMlsvdCompression

def dot2 (a1 a2 b1 b2 : Int) : Int := a1 * b1 + a2 * b2
def hh1 (v1 v2 x1 x2 : Int) : Int := dot2 v1 v2 v1 v2 * x1 - 2 * v1 * dot2 v1 v2 x1 x2
def hh2 (v1 v2 x1 x2 : Int) : Int := dot2 v1 v2 v1 v2 * x2 - 2 * v2 * dot2 v1 v2 x1 x2
def svdClamp (iLen k : Int) : Int := min iLen (max 1 k)

private theorem sub_add_sub_two (a b c d : Int) :
    (a - b) + (c - d) = (a + c) - (b + d) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc a (-b) (c + -d), Int.add_comm (-b) (c + -d)]
  rw [Int.add_assoc c (-d) (-b), ← Int.add_assoc a c (-d + -b), Int.add_comm (-d) (-b)]

private theorem a_sub_two_a (a : Int) : a - 2 * a = -a := by
  rw [Int.two_mul, Int.sub_eq_add_neg, Int.neg_add, ← Int.add_assoc a (-a) (-a)]
  rw [Int.add_right_neg, Int.zero_add]

theorem dot2_symm (a1 a2 b1 b2 : Int) : dot2 a1 a2 b1 b2 = dot2 b1 b2 a1 a2 := by
  unfold dot2
  rw [Int.mul_comm a1 b1, Int.mul_comm a2 b2]

theorem hh_flips_v_component (v1 v2 x1 x2 : Int) :
    dot2 v1 v2 (hh1 v1 v2 x1 x2) (hh2 v1 v2 x1 x2) =
      -(dot2 v1 v2 v1 v2 * dot2 v1 v2 x1 x2) := by
  unfold hh1 hh2 dot2
  rw [Int.mul_sub v1, Int.mul_sub v2, sub_add_sub_two]
  rw [← Int.mul_assoc v1 (v1 * v1 + v2 * v2) x1, Int.mul_comm v1 (v1 * v1 + v2 * v2), Int.mul_assoc (v1 * v1 + v2 * v2) v1 x1]
  rw [← Int.mul_assoc v2 (v1 * v1 + v2 * v2) x2, Int.mul_comm v2 (v1 * v1 + v2 * v2), Int.mul_assoc (v1 * v1 + v2 * v2) v2 x2]
  rw [← Int.mul_add (v1 * v1 + v2 * v2) (v1 * x1) (v2 * x2)]
  rw [← Int.mul_assoc v1 (2 * v1) (v1 * x1 + v2 * x2), ← Int.mul_assoc v2 (2 * v2) (v1 * x1 + v2 * x2)]
  rw [Int.mul_comm v1 (2 * v1), Int.mul_assoc 2 v1 v1, Int.mul_comm v2 (2 * v2), Int.mul_assoc 2 v2 v2]
  rw [← Int.add_mul (2 * (v1 * v1)) (2 * (v2 * v2)) (v1 * x1 + v2 * x2)]
  rw [← Int.mul_add 2 (v1 * v1) (v2 * v2), Int.mul_assoc 2 (v1 * v1 + v2 * v2) (v1 * x1 + v2 * x2)]
  exact a_sub_two_a ((v1 * v1 + v2 * v2) * (v1 * x1 + v2 * x2))

theorem hh_self_1 (v1 v2 : Int) : hh1 v1 v2 v1 v2 = -(dot2 v1 v2 v1 v2 * v1) := by
  unfold hh1
  have h : 2 * v1 * dot2 v1 v2 v1 v2 = 2 * (dot2 v1 v2 v1 v2 * v1) := by
    rw [Int.mul_assoc 2 v1 (dot2 v1 v2 v1 v2), Int.mul_comm v1 (dot2 v1 v2 v1 v2)]
  rw [h]
  exact a_sub_two_a (dot2 v1 v2 v1 v2 * v1)

theorem hh_self_2 (v1 v2 : Int) : hh2 v1 v2 v1 v2 = -(dot2 v1 v2 v1 v2 * v2) := by
  unfold hh2
  have h : 2 * v2 * dot2 v1 v2 v1 v2 = 2 * (dot2 v1 v2 v1 v2 * v2) := by
    rw [Int.mul_assoc 2 v2 (dot2 v1 v2 v1 v2), Int.mul_comm v2 (dot2 v1 v2 v1 v2)]
  rw [h]
  exact a_sub_two_a (dot2 v1 v2 v1 v2 * v2)

theorem hh_orth_fixed_1 {v1 v2 x1 x2 : Int} (hd : dot2 v1 v2 x1 x2 = 0) :
    hh1 v1 v2 x1 x2 = dot2 v1 v2 v1 v2 * x1 := by
  unfold hh1
  rw [hd, Int.mul_zero, Int.sub_zero]

theorem hh_orth_fixed_2 {v1 v2 x1 x2 : Int} (hd : dot2 v1 v2 x1 x2 = 0) :
    hh2 v1 v2 x1 x2 = dot2 v1 v2 v1 v2 * x2 := by
  unfold hh2
  rw [hd, Int.mul_zero, Int.sub_zero]

theorem hh_bilinear_formula (v1 v2 x1 x2 y1 y2 : Int) :
    dot2 (hh1 v1 v2 x1 x2) (hh2 v1 v2 x1 x2) y1 y2 =
      dot2 v1 v2 v1 v2 * dot2 x1 x2 y1 y2 - 2 * dot2 v1 v2 x1 x2 * dot2 v1 v2 y1 y2 := by
  unfold hh1 hh2 dot2
  rw [Int.sub_mul, Int.sub_mul, sub_add_sub_two]
  rw [Int.mul_assoc (v1 * v1 + v2 * v2) x1 y1, Int.mul_assoc (v1 * v1 + v2 * v2) x2 y2]
  rw [← Int.mul_add (v1 * v1 + v2 * v2) (x1 * y1) (x2 * y2)]
  rw [Int.mul_assoc (2 * v1) (v1 * x1 + v2 * x2) y1, Int.mul_assoc (2 * v2) (v1 * x1 + v2 * x2) y2]
  rw [Int.mul_comm (v1 * x1 + v2 * x2) y1, Int.mul_comm (v1 * x1 + v2 * x2) y2]
  rw [← Int.mul_assoc (2 * v1) y1 (v1 * x1 + v2 * x2), ← Int.mul_assoc (2 * v2) y2 (v1 * x1 + v2 * x2)]
  rw [Int.mul_assoc 2 v1 y1, Int.mul_assoc 2 v2 y2]
  rw [← Int.add_mul (2 * (v1 * y1)) (2 * (v2 * y2)) (v1 * x1 + v2 * x2)]
  rw [← Int.mul_add 2 (v1 * y1) (v2 * y2)]
  rw [Int.mul_assoc 2 (v1 * y1 + v2 * y2) (v1 * x1 + v2 * x2)]
  rw [Int.mul_comm (v1 * y1 + v2 * y2) (v1 * x1 + v2 * x2)]
  rw [← Int.mul_assoc 2 (v1 * x1 + v2 * x2) (v1 * y1 + v2 * y2)]

theorem hh_symmetric (v1 v2 x1 x2 y1 y2 : Int) :
    dot2 (hh1 v1 v2 x1 x2) (hh2 v1 v2 x1 x2) y1 y2 =
      dot2 x1 x2 (hh1 v1 v2 y1 y2) (hh2 v1 v2 y1 y2) := by
  rw [hh_bilinear_formula v1 v2 x1 x2 y1 y2]
  rw [dot2_symm x1 x2 (hh1 v1 v2 y1 y2) (hh2 v1 v2 y1 y2)]
  rw [hh_bilinear_formula v1 v2 y1 y2 x1 x2]
  rw [dot2_symm y1 y2 x1 x2]
  rw [Int.mul_assoc 2 (dot2 v1 v2 y1 y2) (dot2 v1 v2 x1 x2)]
  rw [Int.mul_comm (dot2 v1 v2 y1 y2) (dot2 v1 v2 x1 x2)]
  rw [← Int.mul_assoc 2 (dot2 v1 v2 x1 x2) (dot2 v1 v2 y1 y2)]

theorem hh_zero_input_1 (v1 v2 : Int) : hh1 v1 v2 0 0 = 0 := by
  unfold hh1 dot2
  rw [Int.mul_zero v1, Int.mul_zero v2, Int.add_zero, Int.mul_zero, Int.mul_zero, Int.sub_self]

theorem hh_zero_input_2 (v1 v2 : Int) : hh2 v1 v2 0 0 = 0 := by
  unfold hh2 dot2
  rw [Int.mul_zero v1, Int.mul_zero v2, Int.add_zero, Int.mul_zero, Int.mul_zero, Int.sub_self]

theorem hh_zero_reflector_1 (x1 x2 : Int) : hh1 0 0 x1 x2 = 0 := by
  unfold hh1 dot2
  rw [Int.zero_mul, Int.add_zero, Int.zero_mul, Int.mul_zero, Int.zero_mul, Int.sub_self]

theorem hh_zero_reflector_2 (x1 x2 : Int) : hh2 0 0 x1 x2 = 0 := by
  unfold hh2 dot2
  rw [Int.zero_mul, Int.add_zero, Int.zero_mul, Int.mul_zero, Int.zero_mul, Int.sub_self]

theorem hh_involution_1 (v1 v2 x1 x2 : Int) :
    hh1 v1 v2 (hh1 v1 v2 x1 x2) (hh2 v1 v2 x1 x2) =
      dot2 v1 v2 v1 v2 * dot2 v1 v2 v1 v2 * x1 := by
  have hsub1 :
      hh1 v1 v2 (hh1 v1 v2 x1 x2) (hh2 v1 v2 x1 x2) =
      dot2 v1 v2 v1 v2 * hh1 v1 v2 x1 x2 - 2 * v1 * dot2 v1 v2 (hh1 v1 v2 x1 x2) (hh2 v1 v2 x1 x2) := rfl
  rw [hsub1, hh_flips_v_component]
  rw [Int.mul_neg (2 * v1) (dot2 v1 v2 v1 v2 * dot2 v1 v2 x1 x2), Int.sub_eq_add_neg, Int.neg_neg]
  unfold hh1
  rw [Int.mul_sub (dot2 v1 v2 v1 v2) (dot2 v1 v2 v1 v2 * x1) (2 * v1 * dot2 v1 v2 x1 x2)]
  rw [← Int.mul_assoc (dot2 v1 v2 v1 v2) (dot2 v1 v2 v1 v2) x1]
  have hcancel :
      dot2 v1 v2 v1 v2 * (2 * v1 * dot2 v1 v2 x1 x2) =
      2 * v1 * (dot2 v1 v2 v1 v2 * dot2 v1 v2 x1 x2) := by
    rw [← Int.mul_assoc (dot2 v1 v2 v1 v2) (2 * v1) (dot2 v1 v2 x1 x2)]
    rw [Int.mul_comm (dot2 v1 v2 v1 v2) (2 * v1)]
    rw [Int.mul_assoc (2 * v1) (dot2 v1 v2 v1 v2) (dot2 v1 v2 x1 x2)]
  rw [hcancel, Int.sub_add_cancel]

theorem hh_involution_2 (v1 v2 x1 x2 : Int) :
    hh2 v1 v2 (hh1 v1 v2 x1 x2) (hh2 v1 v2 x1 x2) =
      dot2 v1 v2 v1 v2 * dot2 v1 v2 v1 v2 * x2 := by
  have hsub2 :
      hh2 v1 v2 (hh1 v1 v2 x1 x2) (hh2 v1 v2 x1 x2) =
      dot2 v1 v2 v1 v2 * hh2 v1 v2 x1 x2 - 2 * v2 * dot2 v1 v2 (hh1 v1 v2 x1 x2) (hh2 v1 v2 x1 x2) := rfl
  rw [hsub2, hh_flips_v_component]
  rw [Int.mul_neg (2 * v2) (dot2 v1 v2 v1 v2 * dot2 v1 v2 x1 x2), Int.sub_eq_add_neg, Int.neg_neg]
  unfold hh2
  rw [Int.mul_sub (dot2 v1 v2 v1 v2) (dot2 v1 v2 v1 v2 * x2) (2 * v2 * dot2 v1 v2 x1 x2)]
  rw [← Int.mul_assoc (dot2 v1 v2 v1 v2) (dot2 v1 v2 v1 v2) x2]
  have hcancel :
      dot2 v1 v2 v1 v2 * (2 * v2 * dot2 v1 v2 x1 x2) =
      2 * v2 * (dot2 v1 v2 v1 v2 * dot2 v1 v2 x1 x2) := by
    rw [← Int.mul_assoc (dot2 v1 v2 v1 v2) (2 * v2) (dot2 v1 v2 x1 x2)]
    rw [Int.mul_comm (dot2 v1 v2 v1 v2) (2 * v2)]
    rw [Int.mul_assoc (2 * v2) (dot2 v1 v2 v1 v2) (dot2 v1 v2 x1 x2)]
  rw [hcancel, Int.sub_add_cancel]

theorem hh_isometry_norm_sq (v1 v2 x1 x2 : Int) :
    dot2 (hh1 v1 v2 x1 x2) (hh2 v1 v2 x1 x2) (hh1 v1 v2 x1 x2) (hh2 v1 v2 x1 x2) =
      dot2 v1 v2 v1 v2 * dot2 v1 v2 v1 v2 * dot2 x1 x2 x1 x2 := by
  rw [hh_symmetric, hh_involution_1, hh_involution_2]
  have hdot : ∀ a1 a2 b1 b2 : Int, dot2 a1 a2 b1 b2 = a1 * b1 + a2 * b2 := fun _ _ _ _ => rfl
  rw [hdot x1 x2, hdot x1 x2 x1 x2]
  rw [Int.mul_comm x1 (dot2 v1 v2 v1 v2 * dot2 v1 v2 v1 v2 * x1)]
  rw [Int.mul_comm x2 (dot2 v1 v2 v1 v2 * dot2 v1 v2 v1 v2 * x2)]
  rw [Int.mul_assoc (dot2 v1 v2 v1 v2 * dot2 v1 v2 v1 v2) x1 x1]
  rw [Int.mul_assoc (dot2 v1 v2 v1 v2 * dot2 v1 v2 v1 v2) x2 x2]
  rw [Int.mul_add]

theorem svd_clamp_le_dim (iLen k : Int) : svdClamp iLen k <= iLen :=
  Int.min_le_left iLen (max 1 k)

theorem svd_clamp_ge_one {iLen : Int} (h : 1 <= iLen) (k : Int) : 1 <= svdClamp iLen k := by
  unfold svdClamp
  exact Int.le_min.mpr ⟨h, Int.le_max_left 1 k⟩

theorem svd_clamp_unit_dim (k : Int) : svdClamp 1 k = 1 :=
  Int.le_antisymm (svd_clamp_le_dim 1 k) (svd_clamp_ge_one (Int.le_refl 1) k)

theorem svd_clamp_in_range {iLen k : Int} (h1 : 1 <= k) (h2 : k <= iLen) :
    svdClamp iLen k = k := by
  unfold svdClamp
  rw [Int.max_eq_right h1, Int.min_eq_right h2]

theorem svd_clamp_monotone {iLen k1 k2 : Int} (h : k1 <= k2) :
    svdClamp iLen k1 <= svdClamp iLen k2 := by
  unfold svdClamp
  have hm : max 1 k1 <= max 1 k2 :=
    Int.max_le.mpr ⟨Int.le_max_left 1 k2, Int.le_trans h (Int.le_max_right 1 k2)⟩
  exact Int.le_min.mpr ⟨Int.min_le_left iLen (max 1 k1), Int.le_trans (Int.min_le_right iLen (max 1 k1)) hm⟩

end HouseholderMlsvdCompression
