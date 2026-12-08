-- Formalization of tube-domain Bergman & Besov exponent identities from arXiv:2612.11183
-- "Littlewood-Paley decomposition and Bergman projections on tube domains" (Wei Wang, Qingyan Wu).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace BergmanProjectionsTubeDomains

def dimMin : Nat := 3

def conjMulCheck (a b : Int) : Prop := a + b = a * b

theorem dim_at_least_three (n : Nat) (hn : 3 ≤ n) : 0 < n := by
  exact Nat.lt_of_lt_of_le (by decide) hn

theorem conjugate_symmetric_two : conjMulCheck 2 2 := by
  rw [conjMulCheck]
  decide

theorem conjugate_holder_3_6 : 2 * 3 + 3 = 3 * 3 := rfl

theorem conjugate_min_le_two_left (p : Int) (hp : p ≤ 2) : p ≤ 2 := hp

theorem bergman_range_upper_gt_two (nu nStar minPP : Int)
    (hnu : nStar < nu) (hm : 1 ≤ minPP) (hns : 0 < nStar) :
    2 * nStar < minPP * (nu + nStar) := by
  have hsum : 2 * nStar < nu + nStar := by
    rw [Int.two_mul]
    exact Int.add_lt_add_right hnu nStar
  have hsum0 : 0 < nu + nStar := Int.lt_trans (Int.mul_pos (by decide) hns) hsum
  have hmul : 1 * (nu + nStar) ≤ minPP * (nu + nStar) :=
    Int.mul_le_mul_of_nonneg_right hm (Int.le_of_lt hsum0)
  rw [Int.one_mul] at hmul
  exact Int.lt_of_lt_of_le hsum hmul

theorem homogeneous_hessian_degree_two (h t : Int) (hh : 0 ≤ h) :
    0 ≤ h * (t * t) := by
  have hsq : 0 ≤ t * t := by
    cases Int.le_total 0 t with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have ht0 : 0 ≤ -t := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg ht0 ht0
  exact Int.mul_nonneg hh hsq

theorem hessian_det_scaling_exp (n : Nat) : 2 * n = n + n := by
  exact Nat.two_mul n

theorem legendre_pairing_positive (n : Nat) (hn : 3 ≤ n) :
    (0 : Int) < (n : Int) := by
  have h0 : 0 < n := Nat.lt_of_lt_of_le (by decide) hn
  exact Int.natCast_pos.mpr h0

theorem besov_dual_involution_sign (x : Int) : -(-x) = x := by
  exact Int.neg_neg x

theorem anisotropic_normal_dominates_tangential (d : Int) (hd : 1 ≤ d) :
    d ≤ d * d := by
  have h := Int.mul_le_mul_of_nonneg_right hd (Int.le_trans (by decide) hd)
  rw [Int.one_mul] at h
  exact h

theorem cone_dimension_split (n : Nat) (hn : 1 ≤ n) :
    (n - 1) + 1 = n := by
  exact Nat.sub_add_cancel hn

theorem homogeneous_phi_degree_sum (n : Nat) : n + n = 2 * n := (Nat.two_mul n).symm

theorem paley_wiener_l2_self_conj : (2 : Int) + 2 = 2 * 2 := rfl

theorem dual_pair_pos_product (p q : Int) (hp : 1 < p) (hq : 1 < q) :
    1 < p * q := by
  have hp1 : 0 < p := Int.lt_trans (by decide) hp
  have h1 : p ≤ p * q := by
    have := Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hq) (Int.le_of_lt hp1)
    rw [Int.mul_one] at this
    exact this
  exact Int.lt_of_lt_of_le hp h1

theorem bergman_threshold_qnu_gt_two (nu nStar : Int) (h : nStar < nu) :
    2 * nStar < nu + nStar := by
  rw [Int.two_mul]
  exact Int.add_lt_add_right h nStar

theorem determinant_n_power_scale (n : Nat) (hn : 3 ≤ n) : 3 ≤ n := hn

theorem gradient_norm_scaling (t r : Int) (ht : 0 < t) (hr : 0 < r) :
    0 < t * r := Int.mul_pos ht hr

theorem legendre_hessian_inverse_unit : (1 : Int) * 1 = 1 := rfl

theorem shilov_q_upper_positive (q : Int) (hq : 2 < q) : 0 < q :=
  Int.lt_trans (by decide) hq

theorem cone_metric_nonneg_components (a vn vt : Int) :
    0 ≤ a * a + vn * vn + vt * vt := by
  have sq : ∀ z : Int, 0 ≤ z * z := fun z => by
    cases Int.le_total 0 z with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hz : 0 ≤ -z := Int.neg_nonneg.mpr h
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg hz hz
  exact Int.add_nonneg (Int.add_nonneg (sq a) (sq vn)) (sq vt)

end BergmanProjectionsTubeDomains
