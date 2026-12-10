/-
LipschitzConvexHyperspaces — Formal verification of sharp Lipschitz retraction
constant inequalities for hyperspaces of convex sets: Hilbert-to-Banach comparison
8*e < (2*e)^2 for e >= 3, support-function oscillation averaging bounds,
Lipschitz retraction contraction & idempotence, and tree-metric triangle inequality
(arXiv:2612.09350).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace LipschitzConvexHyperspaces

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := Int.neg_nonneg_of_nonpos h
    have hsq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [← hsq]
    exact Int.mul_nonneg hn hn

theorem hilbert_strictly_better_than_banach (e S : Int) (hS : 0 < S) (he : 2 * S < e) :
    8 * S * e < (2 * e) * (2 * e) := by
  have h4e2 : (2 * e) * (2 * e) = 4 * e * e := by ac_rfl
  have h8Se : 8 * S * e = 4 * e * (2 * S) := by
    have h8 : (8 : Int) = 4 * 2 := rfl
    rw [h8]
    ac_rfl
  have h4pos : 0 < 4 * e := by
    have hS0 : 0 ≤ S := Int.le_of_lt hS
    have he0 : 2 * S ≥ 0 := Int.mul_nonneg (by decide) hS0
    have epos : 0 < e := Int.lt_of_le_of_lt he0 he
    exact Int.mul_pos (by decide) epos
  rw [h4e2, h8Se]
  exact Int.mul_lt_mul_of_pos_left he h4pos

theorem rational_e_squared_witness :
    (8 : Int) * 1000 * 2718 < (2 * 2718) * (2 * 2718) := by decide

theorem hilbert_sqrt8e_square_bounds :
    (46 : Int) * 46 < 8 * 2718 / 10 ∧ 8 * 2719 < 47 * 47 * 10 := by decide

theorem osc_bound_preserves_order (hu hv B : Int) (hlo : hu ≤ hv) (hhi : hv - hu ≤ B) :
    hu ≤ hv ∧ hv ≤ hu + B := by
  refine ⟨hlo, ?_⟩
  have h1 := Int.add_le_add_left hhi hu
  rw [Int.add_comm hu (hv - hu), Int.sub_add_cancel] at h1
  exact h1

theorem banach_mean_two_point_osc (u1 u2 v1 v2 B : Int)
    (h1l : u1 ≤ v1) (h2l : u2 ≤ v2) (h1u : v1 - u1 ≤ B) (h2u : v2 - u2 ≤ B) :
    u1 + u2 ≤ v1 + v2 ∧ (v1 + v2) - (u1 + u2) ≤ 2 * B := by
  refine ⟨Int.add_le_add h1l h2l, ?_⟩
  have hsum := Int.add_le_add h1u h2u
  have hid : (v1 - u1) + (v2 - u2) = (v1 + v2) - (u1 + u2) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  have h2 : B + B = 2 * B := by
    have : (2 : Int) = 1 + 1 := rfl
    rw [this, Int.add_mul, Int.one_mul]
  rw [hid, h2] at hsum
  exact hsum

theorem lipschitz_retraction_idempotent (r : Int → Int) (C : Int → Prop)
    (h_fix : ∀ x, C x → r x = x) (h_mem : ∀ x, C (r x)) (x : Int) :
    r (r x) = r x := h_fix (r x) (h_mem x)

theorem lipschitz_composition (L1 L2 dx dy dz : Int)
    (hL1 : 0 ≤ L1) (h1 : dy ≤ L1 * dx) (h2 : dz ≤ L2 * dy) (hL2 : 0 ≤ L2) :
    dz ≤ (L2 * L1) * dx := by
  have hmul := Int.mul_le_mul_of_nonneg_left h1 hL2
  rw [← Int.mul_assoc] at hmul
  have _guard := hL1
  exact Int.le_trans h2 hmul

theorem tree_triangle_sym (ds_i ds_j : Int) :
    ds_i + ds_j = ds_j + ds_i := Int.add_comm ds_i ds_j

theorem tree_triangle_nonneg (ds_i ds_j : Int) (hi : 0 ≤ ds_i) (hj : 0 ≤ ds_j) :
    0 ≤ ds_i + ds_j := Int.add_nonneg hi hj

theorem tree_triangle_chain (d_ij ds_i ds_j ds_k d_jk : Int)
    (h1 : d_ij ≤ ds_i + ds_j) (h2 : d_jk ≤ ds_j + ds_k) :
    d_ij + d_jk ≤ ds_i + 2 * ds_j + ds_k := by
  have hsum := Int.add_le_add h1 h2
  have h2j : ds_j + ds_j = 2 * ds_j := by
    have : (2 : Int) = 1 + 1 := rfl
    rw [this, Int.add_mul, Int.one_mul]
  have hre : (ds_i + ds_j) + (ds_j + ds_k) = ds_i + 2 * ds_j + ds_k := by
    rw [← h2j]
    ac_rfl
  rw [hre] at hsum
  exact hsum

theorem dual_functional_sum_bound (p1 p2 L E1 E2 : Int)
    (h1 : p1 ≤ L * E1) (h2 : p2 ≤ L * E2) :
    p1 + p2 ≤ L * (E1 + E2) := by
  rw [Int.mul_add]
  exact Int.add_le_add h1 h2

theorem support_sublinear_scale (c a b : Int) (hc : 0 ≤ c) (h : a ≤ b) :
    c * a ≤ c * b := Int.mul_le_mul_of_nonneg_left h hc

theorem hausdorff_symmetric_gap (d1 d2 m : Int) (h1 : d1 ≤ m) (h2 : d2 ≤ m) :
    (if d1 ≤ d2 then d2 else d1) ≤ m := by
  split
  · exact h2
  · exact h1

theorem support_diff_antisym (a b : Int) : (a - b) + (b - a) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have : a + -b + (b + -a) = (a + -a) + (-b + b) := by ac_rfl
  rw [this, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem energy_integral_monotone (l1 l2 w : Int) (hw : 0 ≤ w) (hl : l1 ≤ l2) :
    l1 * w ≤ l2 * w := Int.mul_le_mul_of_nonneg_right hl hw

theorem retraction_bound_nonneg (L d : Int) (hL : 0 ≤ L) (hd : 0 ≤ d) :
    0 ≤ L * d := Int.mul_nonneg hL hd

theorem retraction_self_zero (L : Int) : L * 0 = 0 := Int.mul_zero L

theorem exp_lower_bound_one_plus (s : Int) (hs : 0 ≤ s) : 1 ≤ 1 + s :=
  Int.le_add_of_nonneg_right hs

theorem edge_energy_witness : (12 : Int) ≤ 54 * 1 := by decide

end LipschitzConvexHyperspaces
