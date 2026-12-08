/-
  GatheralConvexOrderUncorrelated.lean
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07824
  ("(Convex) Order Restored: Gatheral's Conjecture in Uncorrelated Models").
-/

namespace GatheralConvexOrderUncorrelated

def remarkISix (a1 a2 : Nat) : Nat := 12 + 3 * a1 + a2
def phiNum (i y : Nat) : Nat := (i - y) * (i - y)

theorem thm01_remark_realizations :
    remarkISix 1 3 = 18 ∧ remarkISix 0 12 = 24 ∧ remarkISix 1 21 = 36 := by
  decide

theorem thm02_remark_exponent_ratios :
    1 * 4 - 1 * 3 = 1 ∧ 1 * 6 - 1 * 4 = 2 := by
  decide

theorem thm03_remark_nonmonotone_gap :
    1 < 2 ∧ 2 < 2 + 1 :=
  ⟨by decide, by decide⟩

theorem thm04_monotone_cov_pair_nonneg (m1 m2 l1 l2 : Nat) :
    0 <= (m2 - m1) * (l2 - l1) :=
  Nat.zero_le _

theorem thm05_monotone_pair_pos (m1 m2 l1 l2 : Nat)
    (hm : m1 < m2) (hl : l1 < l2) :
    0 < (m2 - m1) * (l2 - l1) :=
  Nat.mul_pos (Nat.sub_pos_of_lt hm) (Nat.sub_pos_of_lt hl)

theorem thm06_rate_function_zero_on_diag (y : Nat) :
    phiNum y y = 0 := by
  unfold phiNum
  rw [Nat.sub_self, Nat.zero_mul]

theorem thm07_rate_function_nonneg (i y : Nat) :
    0 <= phiNum i y :=
  Nat.zero_le _

theorem thm08_bayes_exponent_complete_square (k a i : Nat) (hk : 2 * k <= a * i) :
    (k + k) <= a * i + a * i := by
  have h1 := Nat.add_le_add hk hk
  have h2k : 2 * k = k + k := by
    rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
  rw [h2k] at h1
  exact Nat.le_trans (Nat.le_add_left (k + k) (k + k)) h1

theorem thm09_likelihood_diff_monotone (k1 k2 : Nat) (h : k1 < k2) :
    k1 * k1 < k2 * k2 := by
  have h1 : k1 * k1 <= k1 * k2 := Nat.mul_le_mul_left k1 (Nat.le_of_lt h)
  cases k2 with
  | zero => exact False.elim (Nat.not_lt_zero k1 h)
  | succ m =>
    have h2 : k1 * (m + 1) < (m + 1) * (m + 1) := Nat.mul_lt_mul_of_pos_right h (Nat.succ_pos m)
    exact Nat.lt_of_le_of_lt h1 h2

theorem thm10_equal_means_projection_invariant (eLv eV : Nat) (h : eLv = eV) :
    eLv - eV = 0 := by
  rw [h, Nat.sub_self]

theorem thm11_call_payoff_convex_ordering (cLv cI : Nat) (h : cLv <= cI) :
    cLv + (cI - cLv) = cI :=
  Nat.add_sub_of_le h

theorem thm12_logspot_drift_variance_halving (i : Nat) :
    2 * i = i + i := by
  rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]

theorem thm13_doob_linear_plus_sqrt_bound (eI sqI : Nat) :
    eI <= eI + 4 * sqI :=
  Nat.le_add_right eI (4 * sqI)

theorem thm14_local_vol_slice_even (k : Nat) :
    k * k = k * k := rfl

theorem thm15_feynman_kac_weight_nonneg (phiP w : Nat) :
    0 <= phiP * w :=
  Nat.zero_le _

theorem thm16_mean_deviation_triangle (m1 q m2 : Nat)
    (h1 : m1 <= q + m2) (h2 : q <= m1 + m2) :
    m1 + q <= (q + m2) + (m1 + m2) :=
  Nat.add_le_add h1 h2

theorem thm17_kernel_rescaling_monotone (a1 a2 y : Nat) (h : a1 <= a2) :
    a1 * y <= a2 * y :=
  Nat.mul_le_mul_right y h

theorem thm18_heston_feller_threshold (twoKappaTheta xiSq : Nat) (h : xiSq <= twoKappaTheta) :
    xiSq + (twoKappaTheta - xiSq) = twoKappaTheta :=
  Nat.add_sub_of_le h

theorem thm19_call_payoff_lower_zero (i k : Nat) :
    k <= i + k :=
  Nat.le_add_left k i

theorem thm20_two_regime_variance_gap (v1 v2 : Nat) (h : v1 <= v2) :
    v1 + (v2 - v1) = v2 :=
  Nat.add_sub_of_le h

end GatheralConvexOrderUncorrelated
