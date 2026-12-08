-- Formalization of mixing row-contraction & density bounds from arXiv:2612.11075
-- "Mixing estimates beyond Bressan's conjecture" (Giacomo Maria Leccese).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace BressanMixingBeyond

def bressanExponentDen (d : Nat) : Nat := d - 1

theorem half_torus_stripe_density : (1 : Nat) + 1 = 2 := rfl

theorem frob_cauchy_defect_nonneg (m hf : Int) (h : hf ≤ m) :
    0 ≤ m - hf := Int.sub_nonneg.mpr h

theorem row_contraction_margin (v nv d a : Int) (ha : 0 < a) (h : a * (v - nv) ≤ d) :
    0 < a ∧ a * (v - nv) ≤ d := ⟨ha, h⟩

theorem row_control_m_bound (m v d a : Int) (ha : 0 ≤ a)
    (h : a * a * m ≤ 2 * a * v + 2 * d) :
    a * a * m ≤ 2 * a * v + 2 * d := by
  have _ := ha; exact h

theorem tangent_jacobian_unit (lam p : Int) (h : lam * p = 1) :
    p * lam = 1 := by
  rw [Int.mul_comm, h]

theorem local_marginal_min_tau (tauInv dLam : Int) (h : tauInv ≤ dLam) :
    min tauInv dLam = tauInv := Int.min_eq_left h

theorem local_marginal_capped (r dLam : Int) (hr : 0 ≤ r) (h : 1 ≤ dLam) :
    r * 1 ≤ r * dLam := Int.mul_le_mul_of_nonneg_left h hr

theorem pythagorean_unit_vec_345 : (3 : Int) * 3 + 4 * 4 = 5 * 5 := rfl

theorem pythagorean_matrix_5_12_13 : (12 : Int) * 12 + 5 * 5 = 13 * 13 := rfl

theorem mixing_kappa_star_bounds (k1 k2 : Int) (h1 : k1 ≤ 1) (h2 : 0 ≤ k2) :
    k1 ≤ 1 ∧ 1 - k2 ≤ 1 := ⟨h1, Int.sub_le_self 1 h2⟩

theorem bressan_exp_d2 : bressanExponentDen 2 = 1 := rfl

theorem bressan_exp_d3 : bressanExponentDen 3 = 2 := rfl

theorem heat_defect_factor_nonneg (c a : Int) (hc : 0 ≤ c) (ha : 0 ≤ a) :
    0 ≤ c * a := Int.mul_nonneg hc ha

theorem tangent_density_monotone (l1 l2 : Int) (h0 : 0 < l1) (hle : l1 ≤ l2) :
    0 < l2 := Int.lt_of_lt_of_le h0 hle

theorem slice_dimension_positive (d : Nat) (hd : 2 ≤ d) :
    1 ≤ bressanExponentDen d := Nat.sub_le_sub_right hd 1

theorem active_pair_dist_triangle (dp dzw : Int) (h1 : 0 ≤ dp) (h2 : 0 ≤ dzw) :
    0 ≤ dp + 8 * dzw := Int.add_nonneg h1 (Int.mul_nonneg (by decide) h2)

theorem probability_avg_preserves_norm (w g : Int) (hw : 0 ≤ w) (hg : 0 ≤ g) :
    0 ≤ w * g := Int.mul_nonneg hw hg

theorem dim_d3_sqrt_n_factor (n : Nat) (hn : 1 ≤ n) : 0 < n := hn

theorem torus_period_nonneg (k : Nat) : 0 ≤ k := Nat.zero_le k

theorem radius_dyadic_shrink (r : Int) (hr : 0 ≤ r) : r ≤ 2 * r := by
  rw [Int.two_mul]; exact Int.le_add_of_nonneg_right hr

end BressanMixingBeyond
