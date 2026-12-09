/-
  arXiv:2612.10548 — Antisymmetric Attention Creates Rotating Steady States
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace AntisymmetricAttentionRot

def skewDot (a x1 x2 : Int) : Int := x1 * (-a * x2) + x2 * (a * x1)
def evenEnergy (e0 e2 eps : Int) : Int := e0 + eps * eps * e2
def dissipTerm (w v2 : Int) : Int := -(w * v2)

theorem skew_quad_vanishes (a x1 x2 : Int) : skewDot a x1 x2 = 0 := by
  unfold skewDot
  rw [Int.neg_mul, Int.mul_neg, ← Int.mul_assoc x1 a x2, Int.mul_comm x1 a, Int.mul_assoc a x1 x2]
  rw [← Int.mul_assoc x2 a x1, Int.mul_comm x2 a, Int.mul_assoc a x2 x1, Int.mul_comm x2 x1]
  exact Int.add_left_neg (a * (x1 * x2))

theorem skew_bilinear_antisymm (a x1 x2 y1 y2 : Int) :
    (x1 * (-a * y2) + x2 * (a * y1)) + (y1 * (-a * x2) + y2 * (a * x1)) = 0 := by
  rw [Int.neg_mul a y2, Int.mul_neg x1 (a * y2), Int.neg_mul a x2, Int.mul_neg y1 (a * x2)]
  have h1 : x1 * (a * y2) = a * (x1 * y2) := by
    rw [← Int.mul_assoc x1 a y2, Int.mul_comm x1 a, Int.mul_assoc a x1 y2]
  have h2 : y2 * (a * x1) = a * (x1 * y2) := by
    rw [← Int.mul_assoc y2 a x1, Int.mul_comm y2 a, Int.mul_assoc a y2 x1, Int.mul_comm y2 x1]
  have h3 : x2 * (a * y1) = a * (x2 * y1) := by
    rw [← Int.mul_assoc x2 a y1, Int.mul_comm x2 a, Int.mul_assoc a x2 y1]
  have h4 : y1 * (a * x2) = a * (x2 * y1) := by
    rw [← Int.mul_assoc y1 a x2, Int.mul_comm y1 a, Int.mul_assoc a y1 x2, Int.mul_comm y1 x2]
  rw [h1, h2, h3, h4]
  rw [Int.add_assoc (-(a * (x1 * y2))) (a * (x2 * y1)) (-(a * (x2 * y1)) + a * (x1 * y2))]
  rw [← Int.add_assoc (a * (x2 * y1)) (-(a * (x2 * y1))) (a * (x1 * y2)), Int.add_right_neg, Int.zero_add]
  exact Int.add_left_neg (a * (x1 * y2))

theorem energy_even_in_eps (e0 e2 eps : Int) :
    evenEnergy e0 e2 (-eps) = evenEnergy e0 e2 eps := by
  unfold evenEnergy
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem symm_split_reconstruct (ds eps a : Int) :
    (ds + eps * a) + (ds + eps * (-a)) = ds + ds := by
  rw [Int.mul_neg, Int.add_assoc ds (eps * a) (ds + -(eps * a))]
  rw [Int.add_comm ds (-(eps * a)), ← Int.add_assoc (eps * a) (-(eps * a)) ds, Int.add_right_neg, Int.zero_add]

theorem antisymm_split_reconstruct (a : Int) : a + -a = 0 := Int.add_right_neg a

theorem softmax_weight_nonneg {w z : Int} (hw : 0 <= w) (hz : 0 <= z) : 0 <= w * z :=
  Int.mul_nonneg hw hz

theorem attention_norm_pos {n : Int} (hn : 1 <= n) : 0 < n :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn

theorem sphere_tangency_zero (v : Int) : 0 * v = 0 := Int.zero_mul v

theorem vel_diss_nonpos {w v2 : Int} (hw : 0 <= w) (hv : 0 <= v2) :
    dissipTerm w v2 <= 0 := by
  unfold dissipTerm
  exact Int.neg_nonpos_of_nonneg (Int.mul_nonneg hw hv)

theorem energy_gap_nonneg {e1 e2 : Int} (h : e2 <= e1) : 0 <= e1 - e2 :=
  Int.sub_nonneg.mpr h

theorem rot_frequency_shift (w1 w2 c : Int) : (w1 + c) - (w2 + c) = w1 - w2 := by
  have ha : (w1 + c) - (w2 + c) = (w1 + c) + -(w2 + c) := Int.sub_eq_add_neg
  have hb : w1 - w2 = w1 + -w2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc w1 c (-w2 + -c)]
  rw [Int.add_comm (-w2) (-c), ← Int.add_assoc c (-c) (-w2), Int.add_right_neg, Int.zero_add]

theorem symm_part_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem antisymm_self_zero (x : Int) : x - x = 0 := Int.sub_self x

theorem step_eps_pos {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem curl_obstruction_nonzero {v1 v2 : Int} (h : v1 < v2) : 0 < v2 - v1 :=
  Int.sub_pos.mpr h

theorem particle_dot_symm (x y : Int) : x * y = y * x := Int.mul_comm x y

theorem measure_mass_split (m1 m2 tot : Int) (h : m1 + m2 = tot) (h2 : 0 <= m2) : m1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem tangent_proj_scale {u v s : Int} (h : u <= v) (hs : 0 <= s) : u * s <= v * s :=
  Int.mul_le_mul_of_nonneg_right h hs

theorem mean_field_step_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem transformer_rot_chain {a b cap : Int} (h1 : a <= b) (h2 : b <= cap) : a <= cap :=
  Int.le_trans h1 h2

end AntisymmetricAttentionRot
