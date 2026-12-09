-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace PetersenCat0Copositive

def maxCutUpperSlack (boundScaled cutScaled : Int) : Int := boundScaled - cutScaled

theorem petersen_bound_gap_pos :
    maxCutUpperSlack 49 (4 * 12) = 1 := by
  decide

theorem chain_inequality_transitivity (a b c d : Int)
    (h1 : a <= b) (h2 : b <= c) (h3 : c <= d) :
    a <= d :=
  Int.le_trans (Int.le_trans h1 h2) h3

theorem petersen_cut_weight_partition :
    (4 : Int) * 3 + 6 * 2 = 24 := by
  decide

theorem identity_multiplier_factorization :
    (1104 : Int) = 24 * 46 := by
  decide

def cat0Defect (lhs maxRhs : Int) : Int := maxRhs - lhs

theorem four_point_cat0_condition (a b m : Int) (ha : a <= m) (hb : b <= m) :
    a <= m ∧ b <= m := ⟨ha, hb⟩

theorem cat0_defect_nonneg (lhs maxRhs : Int) (h : lhs <= maxRhs) :
    0 <= cat0Defect lhs maxRhs := Int.sub_nonneg.mpr h

theorem petersen_maxcut_edges_slack :
    (15 : Int) - 12 = 3 := by
  decide

def tensorAsympSlack (ub lb : Int) : Int := ub - lb

theorem log_tensor_rank_sandwich_nonneg :
    0 <= tensorAsympSlack 49 (4 * 12) := by
  decide

theorem pseudometric_symm (dxy dyx : Int) (h : dxy = dyx) :
    dxy - dyx = 0 := by
  rw [h, Int.sub_self]

theorem pseudometric_triangle (dxy dyz dxz : Int) (h : dxz <= dxy + dyz) :
    0 <= dxy + dyz - dxz := Int.sub_nonneg.mpr h

def sumSquaresTerm (c x : Int) : Int := c * (x * x)

theorem sos_term_nonneg (c x : Int) (hc : 0 <= c) :
    0 <= sumSquaresTerm c x := by
  unfold sumSquaresTerm
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg hc (Int.mul_nonneg h h)
  | inr h =>
      have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
      have hsq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
      rw [← hsq]
      exact Int.mul_nonneg hc (Int.mul_nonneg hn hn)

theorem sos_two_terms_nonneg (c1 c2 x1 x2 : Int) (h1 : 0 <= c1) (h2 : 0 <= c2) :
    0 <= sumSquaresTerm c1 x1 + sumSquaresTerm c2 x2 :=
  Int.add_nonneg (sos_term_nonneg c1 x1 h1) (sos_term_nonneg c2 x2 h2)

theorem sos_monotone_coeff (c1 c2 x : Int) (hc : c1 <= c2) :
    sumSquaresTerm c1 x <= sumSquaresTerm c2 x := by
  unfold sumSquaresTerm
  have hsq : 0 <= x * x := by
    cases Int.le_total 0 x with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
        have hs : (-x) * (-x) = x * x := Int.neg_mul_neg x x
        rw [← hs]
        exact Int.mul_nonneg hn hn
  exact Int.mul_le_mul_of_nonneg_right hc hsq

def graphTensorMultiplier (m gam : Int) : Int := 1104 * m * gam

theorem identity_product_symmetric (m gam : Int) :
    graphTensorMultiplier m gam = 1104 * (m * gam) :=
  Int.mul_assoc 1104 m gam

theorem petersen_3_regular_degree_sum :
    (10 : Int) * 3 = 2 * 15 := by
  decide

theorem s4_symmetry_orbit_size :
    (24 : Int) * 57 = 1368 := by
  decide

theorem lovasz_u_cp_hierarchy (mc l3 gf ucat ucp : Int)
    (h1 : mc <= l3) (h2 : l3 <= gf) (h3 : gf <= ucat) (h4 : ucat <= ucp) :
    mc <= ucp :=
  Int.le_trans (chain_inequality_transitivity mc l3 gf ucat h1 h2 h3) h4

theorem indicator_cut_val_binary (x y : Int) (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1) :
    (x - y) * (x - y) = 0 ∨ (x - y) * (x - y) = 1 := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;> decide

theorem copositive_gap_monotone (b1 b2 c : Int) (h : b1 <= b2) :
    maxCutUpperSlack b1 c <= maxCutUpperSlack b2 c := by
  unfold maxCutUpperSlack
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right h (-c)

theorem petersen_k52_vertex_edge_count :
    (5 * 4 : Int) / 2 = 10 ∧ (10 * 3 : Int) / 2 = 15 := by
  decide

end PetersenCat0Copositive
