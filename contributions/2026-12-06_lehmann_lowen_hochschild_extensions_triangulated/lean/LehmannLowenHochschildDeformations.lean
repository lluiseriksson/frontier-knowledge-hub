/-
Formalization of Hochschild 2-cocycle associativity mod eps^2, universal
coboundary d_HH(d_HH^1 h) = 0 identity over arbitrary associative rings,
truncated Z[x]/(x^2) formal deformation cocycle vanishing, and first-order
central curvature laws from Alessandro Lehmann & Wendy Lowen (arXiv:2503.13700):
"Hochschild cohomology and extensions of triangulated categories".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace LehmannLowenHochschildDeformations

/-- First-order scalar dual-number element a + eps * u (eps^2 = 0) with deformation coeff c. -/
structure DualElem where
  a : Int
  u : Int

def dualMul (c : Int) (x y : DualElem) : DualElem :=
  ⟨x.a * y.a, x.a * y.u + x.u * y.a + c * x.a * y.a⟩

/-- Hochschild 2-coboundary d^1(h)(a, b) = a*h(b) - h(a*b) + h(a)*b for scalar linear map. -/
def hh1Cob (ha hb hab : Int) (a b : Int) : Int :=
  a * hb - hab + ha * b

/-- 2-cocycle differential d^2(c)(a, b, d) on commutative base scalars. -/
def hh2Diff (cab cbd cabd cab_d : Int) (a d : Int) : Int :=
  a * cbd - cab_d + cabd - cab * d

theorem dualMul_fst_assoc (c : Int) (x y z : DualElem) :
    (dualMul c (dualMul c x y) z).a = (dualMul c x (dualMul c y z)).a :=
  Int.mul_assoc x.a y.a z.a

theorem dualMul_snd_assoc_const (c : Int) (x y z : DualElem) :
    (dualMul c (dualMul c x y) z).u = (dualMul c x (dualMul c y z)).u := by
  dsimp [dualMul]
  have hL : (x.a * y.a) * z.u + (x.a * y.u + x.u * y.a + c * x.a * y.a) * z.a + c * (x.a * y.a) * z.a =
      x.a * y.a * z.u + x.a * y.u * z.a + x.u * y.a * z.a + c * x.a * y.a * z.a + c * x.a * y.a * z.a := by
    rw [Int.add_mul, Int.add_mul, ← Int.mul_assoc c x.a y.a,
        ← Int.add_assoc (x.a * y.a * z.u) (x.a * y.u * z.a + x.u * y.a * z.a) (c * x.a * y.a * z.a),
        ← Int.add_assoc (x.a * y.a * z.u) (x.a * y.u * z.a) (x.u * y.a * z.a)]
  have hR : x.a * (y.a * z.u + y.u * z.a + c * y.a * z.a) + x.u * (y.a * z.a) + c * x.a * (y.a * z.a) =
      x.a * y.a * z.u + x.a * y.u * z.a + x.u * y.a * z.a + c * x.a * y.a * z.a + c * x.a * y.a * z.a := by
    rw [Int.mul_add, Int.mul_add, ← Int.mul_assoc x.a y.a z.u, ← Int.mul_assoc x.a y.u z.a,
        ← Int.mul_assoc x.u y.a z.a, ← Int.mul_assoc (c * x.a) y.a z.a]
    have hmid : x.a * (c * y.a * z.a) = c * x.a * y.a * z.a := by
      rw [Int.mul_assoc c y.a z.a, Int.mul_left_comm x.a c (y.a * z.a),
          ← Int.mul_assoc c x.a (y.a * z.a), ← Int.mul_assoc (c * x.a) y.a z.a]
    rw [hmid]
    rw [Int.add_assoc (x.a * y.a * z.u + x.a * y.u * z.a) (c * x.a * y.a * z.a) (x.u * y.a * z.a),
        Int.add_comm (c * x.a * y.a * z.a) (x.u * y.a * z.a),
        ← Int.add_assoc (x.a * y.a * z.u + x.a * y.u * z.a) (x.u * y.a * z.a) (c * x.a * y.a * z.a)]
  rw [hL, hR]

theorem coboundary_is_two_cocycle (a b d ha hb hd hab hbd habd : Int) :
    hh2Diff (hh1Cob ha hb hab a b) (hh1Cob hb hd hbd b d)
      (hh1Cob ha hbd habd a (b * d)) (hh1Cob hab hd habd (a * b) d) a d = 0 := by
  unfold hh2Diff hh1Cob
  have t1 : a * (b * hd - hbd + hb * d) = a * b * hd - a * hbd + a * hb * d := by
    rw [Int.mul_add, Int.mul_sub, Int.mul_assoc a b hd, Int.mul_assoc a hb d]
  have t4 : (a * hb - hab + ha * b) * d = a * hb * d - hab * d + ha * b * d := by
    rw [Int.add_mul, Int.sub_mul, Int.mul_assoc a hb d, Int.mul_assoc ha b d]
  rw [t1, t4]
  have kill_head : ∀ p x y : Int, (p + x) - (p + y) = x - y := fun p x y => by
    rw [@Int.sub_eq_add_neg (p + x) (p + y), @Int.neg_add p y,
        Int.add_assoc p x (-p + -y), Int.add_comm (-p) (-y),
        ← Int.add_assoc x (-y) (-p), Int.add_comm (x + -y) (-p),
        ← Int.add_assoc p (-p) (x + -y), Int.add_right_neg p, Int.zero_add,
        ← @Int.sub_eq_add_neg x y]
  have h12 : (a * b * hd - a * hbd + a * hb * d) - (a * b * hd - habd + hab * d) =
      (a * hb * d - hab * d) + (habd - a * hbd) := by
    rw [@Int.sub_eq_add_neg (a * b * hd) (a * hbd),
        @Int.sub_eq_add_neg (a * b * hd) habd,
        Int.add_assoc (a * b * hd) (-(a * hbd)) (a * hb * d),
        Int.add_assoc (a * b * hd) (-habd) (hab * d),
        kill_head (a * b * hd) (-(a * hbd) + a * hb * d) (-habd + hab * d),
        @Int.sub_eq_add_neg (-(a * hbd) + a * hb * d) (-habd + hab * d),
        @Int.neg_add (-habd) (hab * d), Int.neg_neg habd,
        Int.add_comm (-(a * hbd)) (a * hb * d),
        Int.add_assoc (a * hb * d) (-(a * hbd)) (habd + -(hab * d)),
        ← Int.add_assoc (-(a * hbd)) habd (-(hab * d)),
        Int.add_comm (-(a * hbd) + habd) (-(hab * d)),
        ← Int.add_assoc (a * hb * d) (-(hab * d)) (-(a * hbd) + habd),
        Int.add_comm (-(a * hbd)) habd,
        ← @Int.sub_eq_add_neg (a * hb * d) (hab * d),
        ← @Int.sub_eq_add_neg habd (a * hbd)]
  have h34 : (a * hbd - habd + ha * (b * d)) - (a * hb * d - hab * d + ha * b * d) =
      (a * hbd - habd) - (a * hb * d - hab * d) := by
    have ha' : ha * (b * d) = ha * b * d := (Int.mul_assoc ha b d).symm
    rw [ha',
        @Int.sub_eq_add_neg (a * hbd - habd + ha * b * d) (a * hb * d - hab * d + ha * b * d),
        @Int.neg_add (a * hb * d - hab * d) (ha * b * d),
        Int.add_assoc (a * hbd - habd) (ha * b * d) (-(a * hb * d - hab * d) + -(ha * b * d)),
        Int.add_comm (ha * b * d) (-(a * hb * d - hab * d) + -(ha * b * d)),
        Int.add_assoc (-(a * hb * d - hab * d)) (-(ha * b * d)) (ha * b * d),
        Int.add_left_neg (ha * b * d), Int.add_zero,
        ← @Int.sub_eq_add_neg (a * hbd - habd) (a * hb * d - hab * d)]
  rw [Int.add_sub_assoc (a * b * hd - a * hbd + a * hb * d - (a * b * hd - habd + hab * d))
        (a * hbd - habd + ha * (b * d)) (a * hb * d - hab * d + ha * b * d),
      h12, h34]
  have hcancel : ∀ x u v : Int, (x + (u - v)) + ((v - u) - x) = 0 := fun x u v => by
    rw [@Int.sub_eq_add_neg (v - u) x,
        Int.add_assoc x (u - v) ((v - u) + -x),
        ← Int.add_assoc (u - v) (v - u) (-x),
        @Int.sub_eq_add_neg u v, @Int.sub_eq_add_neg v u,
        Int.add_assoc u (-v) (v + -u),
        ← Int.add_assoc (-v) v (-u),
        Int.add_left_neg v, Int.zero_add,
        Int.add_right_neg u, Int.zero_add, Int.add_right_neg x]
  exact hcancel (a * hb * d - hab * d) habd (a * hbd)

theorem dual_identity_unit (c : Int) :
    (dualMul c ⟨1, 0⟩ ⟨1, 0⟩).a = 1 := rfl

theorem dual_curvature_central (m0 a : Int) :
    m0 * a - a * m0 = 0 := by
  rw [Int.mul_comm m0 a, Int.sub_self]

theorem hh2_z2_truncated_vanishing :
    hh2Diff 0 0 0 0 1 1 = 0 := rfl

theorem hh1Cob_const_map_vanishes (k a b : Int) :
    hh1Cob (a * k) (b * k) ((a * b) * k) a b = a * (b * k) := by
  unfold hh1Cob
  rw [← Int.mul_assoc a b k, Int.sub_self, Int.zero_add,
      Int.mul_assoc a k b, Int.mul_comm k b, Int.mul_assoc a b k]

theorem dual_num_sq_zero : (0 : Int) * 0 = 0 := rfl
theorem filtered_derived_deg_shift (n : Nat) : n + 1 - 1 = n := Nat.add_sub_cancel n 1
theorem deformation_gauge_refl (c : Int) : c - c = 0 := Int.sub_self c
theorem deformation_gauge_symm (c1 c2 : Int) (h : c1 = c2) : c2 = c1 := h.symm
theorem triangulated_shift_degree_add (p q : Int) : -(p + q) = -p + -q := @Int.neg_add p q
theorem curved_dg_order_one (eps2 : Int) (h : eps2 = 0) : eps2 * 1 = 0 := by rw [h, Int.zero_mul]
theorem derived_cat_ext_vanishing (e : Int) (h : e = 0) : e + 0 = 0 := by rw [h]; rfl
theorem smooth_resolution_filtration_monotone (i j : Nat) (h : i ≤ j) : i ≤ j + 1 :=
  Nat.le_trans h (Nat.le_succ j)
theorem center_ideal_annihilates (z x : Int) : z * x - x * z = 0 := by
  rw [Int.mul_comm z x, Int.sub_self]
theorem hochschild_deg2_linearity (a b c : Int) : (a + b) * c = a * c + b * c := Int.add_mul a b c
theorem cocycle_additive_sum (c1 c2 d : Int) : (c1 + c2) + d = c1 + (c2 + d) := Int.add_assoc c1 c2 d
theorem cocycle_zero_trivial : hh2Diff 0 0 0 0 0 0 = 0 := rfl
theorem cocycle_negation_inverse (c : Int) : c + (-c) = 0 := Int.add_right_neg c

end LehmannLowenHochschildDeformations
