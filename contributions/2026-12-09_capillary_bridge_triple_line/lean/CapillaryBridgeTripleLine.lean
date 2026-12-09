/-
  arXiv:2612.10716 — Finite-Size Capillarity & Triple Line in Patterned Slits
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace CapillaryBridgeTripleLine

def linCap2 (h delta cotT : Int) : Int := (h - delta) * cotT
def radSq1 (h c delta : Int) : Int := h * h * (c * c) - delta * delta

theorem trig_circle_norm (c s : Int) (h : c * c + s * s = 1) : 1 - c * c = s * s := by
  have heq := congrArg (fun z => z - c * c) h
  have hs : (c * c + s * s) - c * c = (c * c + s * s) + -(c * c) := Int.sub_eq_add_neg
  rw [hs, Int.add_comm (c * c) (s * s), Int.add_assoc (s * s) (c * c) (-(c * c)),
      Int.add_right_neg, Int.add_zero] at heq
  exact heq.symm

theorem triple_intersect_branch1 (h c s : Int) (hc : c * c + s * s = 1) :
    radSq1 h c (h * (c * c)) = (h * s * c) * (h * s * c) := by
  unfold radSq1
  have hs : 1 - c * c = s * s := trig_circle_norm c s hc
  have hl1 : h * h * (c * c) - (h * (c * c)) * (h * (c * c)) =
      (h * h * (c * c)) * (1 - c * c) := by
    rw [Int.mul_sub, Int.mul_one]
    have hm : (h * (c * c)) * (h * (c * c)) = (h * h * (c * c)) * (c * c) := by
      rw [Int.mul_assoc h (c * c) (h * (c * c)), Int.mul_comm (c * c) (h * (c * c))]
      rw [Int.mul_assoc h (c * c) (c * c)]
      rw [← Int.mul_assoc h h ((c * c) * (c * c)), ← Int.mul_assoc (h * h) (c * c) (c * c)]
    rw [hm]
  have hr1 : (h * h * (c * c)) * (s * s) = (h * s * c) * (h * s * c) := by
    have hm4 (x y z w : Int) : (x * z) * (y * w) = (x * y) * (z * w) := by
      rw [Int.mul_assoc x z (y * w), Int.mul_comm z (y * w), Int.mul_assoc y w z, Int.mul_comm w z, ← Int.mul_assoc x y (z * w)]
    rw [hm4 (h * s) (h * s) c c, hm4 h h s s]
    rw [Int.mul_assoc (h * h) (s * s) (c * c), Int.mul_comm (s * s) (c * c), ← Int.mul_assoc (h * h) (c * c) (s * s)]
  rw [hl1, hs, hr1]

theorem triple_intersect_branch2 (h c s : Int) (hc : c * c + s * s = 1) :
    (h - h * (c * c)) * c = (h * (s * s)) * c := by
  have hs : 1 - c * c = s * s := trig_circle_norm c s hc
  have hf : h - h * (c * c) = h * (1 - c * c) := by
    rw [Int.mul_sub, Int.mul_one]
  rw [hf, hs]

theorem branch2_zero_at_wall (h cotT : Int) : linCap2 h h cotT = 0 := by
  unfold linCap2
  rw [Int.sub_self h, Int.zero_mul]

theorem branch2_monotone_dec {h d1 d2 cotT : Int} (hd : d1 <= d2) (hc : 0 <= cotT) :
    linCap2 h d2 cotT <= linCap2 h d1 cotT := by
  unfold linCap2
  have h1 : h - d2 = h + -d2 := Int.sub_eq_add_neg
  have h2 : h - d1 = h + -d1 := Int.sub_eq_add_neg
  have hsub : h - d2 <= h - d1 := by
    rw [h1, h2]
    exact Int.add_le_add_left (Int.neg_le_neg hd) h
  exact Int.mul_le_mul_of_nonneg_right hsub hc

theorem branch2_nonneg_before_wall {h d cotT : Int} (hd : d <= h) (hc : 0 <= cotT) :
    0 <= linCap2 h d cotT := by
  unfold linCap2
  exact Int.mul_nonneg (Int.sub_nonneg.mpr hd) hc

theorem delta_star_nonneg {h csq : Int} (hh : 0 <= h) (hc : 0 <= csq) :
    0 <= h * csq := Int.mul_nonneg hh hc

theorem delta_star_le_height {h csq : Int} (hh : 0 <= h) (hc : csq <= 1) :
    h * csq <= h := by
  have hm := Int.mul_le_mul_of_nonneg_left hc hh
  rw [Int.mul_one] at hm
  exact hm

theorem slit_gap_margin_nonneg {h delta : Int} (hd : delta <= h) : 0 <= h - delta :=
  Int.sub_nonneg.mpr hd

theorem slit_gap_add_shift (h delta : Int) : (h - delta) + delta = h := by
  have hs : h - delta = h + -delta := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc h (-delta) delta, Int.add_left_neg, Int.add_zero]

theorem rad_sq_nonneg {h c delta : Int} (hbd : delta * delta <= h * h * (c * c)) :
    0 <= radSq1 h c delta := by
  unfold radSq1
  exact Int.sub_nonneg.mpr hbd

theorem rad_sq_at_zero (h c : Int) : radSq1 h c 0 = h * h * (c * c) := by
  unfold radSq1
  have h0 : (0 : Int) * 0 = 0 := rfl
  have hs : h * h * (c * c) - 0 = h * h * (c * c) + -0 := Int.sub_eq_add_neg
  rw [h0, hs]
  exact Int.add_zero (h * h * (c * c))

theorem rad_sq_antitone {h c d1 d2 : Int} (hd : d1 * d1 <= d2 * d2) :
    radSq1 h c d2 <= radSq1 h c d1 := by
  unfold radSq1
  have h1 : h * h * (c * c) - d2 * d2 = h * h * (c * c) + -(d2 * d2) := Int.sub_eq_add_neg
  have h2 : h * h * (c * c) - d1 * d1 = h * h * (c * c) + -(d1 * d1) := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_left (Int.neg_le_neg hd) (h * h * (c * c))

theorem branch1_pos_strict {h c d : Int} (hlt : d * d < h * h * (c * c)) :
    0 < radSq1 h c d := by
  unfold radSq1
  exact Int.sub_pos.mpr hlt

theorem symmetry_neg_shift (h c d : Int) : radSq1 h c (-d) = radSq1 h c d := by
  unfold radSq1
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem slit_width_pos_height {d h : Int} (hd : 0 < d) (hh : d <= h) : 0 < h :=
  Int.lt_of_lt_of_le hd hh

theorem contact_angle_cos_range {c s : Int} (h : c * c + s * s = 1) (hs : 0 <= s * s) :
    c * c <= 1 := by
  have heq := Int.le_add_of_nonneg_right (a := c * c) hs
  rw [h] at heq
  exact heq

theorem contact_angle_sin_range {c s : Int} (h : c * c + s * s = 1) (hc : 0 <= c * c) :
    s * s <= 1 := by
  have heq := Int.le_add_of_nonneg_left (a := s * s) hc
  rw [h] at heq
  exact heq

theorem shift_split_conservation (d1 d2 : Int) : (d1 + d2) - d1 = d2 := by
  rw [Int.add_comm d1 d2, Int.add_sub_cancel]

theorem capillary_stability_envelope {l1 l2 c : Int} (h1 : l1 <= l2) (h2 : l2 <= c) :
    l1 <= c := Int.le_trans h1 h2

end CapillaryBridgeTripleLine
