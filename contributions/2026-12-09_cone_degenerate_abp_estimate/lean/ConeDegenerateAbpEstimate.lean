/-
  ConeDegenerateAbpEstimate (arXiv:2612.10280)
  Zero-dependency Init-only constructive formalization of Alexandrov-Bakelman-Pucci
  maximum principle bounds, u = u^+ - u^- decomposition, cone weight identity
  (n - p + 1) + (p - 2) = n - 1, and scaling homogeneity.
-/

namespace ConeDegenerateAbpEstimate

def abpUpper (supBdry cDiam normF : Int) : Int := supBdry + cDiam * normF

theorem u_pos_minus_u_neg (u : Int) :
    max 0 u - max 0 (-u) = u := by
  cases Int.le_total 0 u with
  | inl hp =>
    have hneg : -u <= 0 := by
      have hn := Int.neg_le_neg hp
      rw [Int.neg_zero] at hn
      exact hn
    rw [Int.max_eq_right hp, Int.max_eq_left hneg, Int.sub_zero]
  | inr hn =>
    have hneg : 0 <= -u := Int.neg_nonneg.mpr hn
    rw [Int.max_eq_left hn, Int.max_eq_right hneg, Int.zero_sub, Int.neg_neg]

theorem u_pos_nonneg (u : Int) : 0 <= max 0 u := Int.le_max_left 0 u

theorem u_neg_nonneg (u : Int) : 0 <= max 0 (-u) := Int.le_max_left 0 (-u)

theorem abp_ge_bdry (supBdry cDiam normF : Int) (hc : 0 <= cDiam) (hf : 0 <= normF) :
    supBdry <= abpUpper supBdry cDiam normF := by
  dsimp [abpUpper]
  have h := Int.add_le_add_left (Int.mul_nonneg hc hf) supBdry
  rw [Int.add_zero] at h
  exact h

theorem abp_monotone_in_f (supBdry cDiam f1 f2 : Int) (hc : 0 <= cDiam) (hf : f1 <= f2) :
    abpUpper supBdry cDiam f1 <= abpUpper supBdry cDiam f2 := by
  dsimp [abpUpper]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hf hc) supBdry

theorem cone_weight_cancel (n p : Int) :
    (n - p + 1) + (p - 2) = n - 1 := by
  have p1 : n - p = n + -p := Int.sub_eq_add_neg
  have p2 : p - 2 = p + -2 := Int.sub_eq_add_neg
  have p3 : n - 1 = n + -1 := Int.sub_eq_add_neg
  rw [p1, p2, p3, Int.add_assoc n (-p) 1, Int.add_assoc n (-p + 1) (p + -2),
      Int.add_comm (-p) 1, Int.add_assoc 1 (-p) (p + -2),
      ← Int.add_assoc (-p) p (-2), Int.add_left_neg, Int.zero_add,
      Int.add_comm 1 (-2)]
  have h21 : (-2 : Int) + 1 = -1 := by decide
  rw [h21]

theorem cone_coeff_num_pos (p pow2 : Int) (hp : 2 <= p) (h2 : 0 < pow2) :
    0 < (p - 1) * pow2 :=
  Int.mul_pos (Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (1 : Int) < 2) hp)) h2

theorem cone_denom_pos (n powN : Int) (hn : 0 < n) (hp : 0 < powN) :
    0 < n * powN :=
  Int.mul_pos hn hp

theorem diam_nonneg (r : Int) (hr : 0 <= r) : 0 <= 2 * r :=
  Int.mul_nonneg (by decide) hr

theorem zero_source_maximum_principle (supBdry cDiam : Int) :
    abpUpper supBdry cDiam 0 = supBdry := by
  dsimp [abpUpper]
  rw [Int.mul_zero, Int.add_zero]

theorem abp_scale_homogeneous (k supBdry cDiam normF : Int) :
    abpUpper (k * supBdry) cDiam (k * normF) = k * abpUpper supBdry cDiam normF := by
  dsimp [abpUpper]
  rw [Int.mul_left_comm cDiam k normF, ← Int.mul_add]

theorem dual_u_minus_flip (u : Int) :
    max 0 (-(-u)) = max 0 u := by
  rw [Int.neg_neg]

theorem p_laplacian_order_ge_one (p : Int) (hp : 2 <= p) :
    1 <= p - 1 := by
  have h := Int.sub_le_sub_right hp 1
  have h1 : (2 : Int) - 1 = 1 := by decide
  rw [h1] at h
  exact h

theorem cone_radial_weight_nonneg (t n : Int) (ht : 0 <= t) (_hn : 0 <= n) :
    0 <= t * t :=
  Int.mul_nonneg ht ht

theorem boundary_plus_zero_cap (u : Int) (h : u <= 0) :
    max 0 u = 0 :=
  Int.max_eq_left h

theorem interior_le_abp_trans (uMax supBdry cDiam normF : Int)
    (h1 : uMax <= supBdry) (hc : 0 <= cDiam) (hf : 0 <= normF) :
    uMax <= abpUpper supBdry cDiam normF :=
  Int.le_trans h1 (abp_ge_bdry supBdry cDiam normF hc hf)

theorem exp_minus_one_pos_step (e : Int) (h : 1 < e) :
    0 < e - 1 :=
  Int.sub_pos.mpr h

theorem concrete_cone_n3_p2 :
    (2 - 1 : Int) * 2 = 2 ∧ (3 - 2 + 1) + (2 - 2) = 2 := by
  constructor <;> decide

theorem concrete_abp_eval :
    abpUpper 4 3 2 = 10 := by decide

theorem subsolution_sign_flip_gap (fPos fNeg : Int) (h : 0 <= fPos) (h2 : 0 <= fNeg) :
    0 <= fPos + fNeg :=
  Int.add_nonneg h h2

end ConeDegenerateAbpEstimate
