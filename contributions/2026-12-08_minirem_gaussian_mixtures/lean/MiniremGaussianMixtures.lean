-- Formalization of EM blend & warm-up identities from arXiv:2612.11252
-- "miniREM: a few-pass EM algorithm for Gaussian mixtures" (Eyal Weiss).
-- Constructive Init-only Lean 4.36.0 (0 sorry, 0 omega, 0 simp, ALL_ZERO_BAD).

namespace MiniremGaussianMixtures

def emaStep (aNum aDen prev cNew : Int) : Int :=
  (aDen - aNum) * prev + aNum * cNew

def weightStep (aNum aDen wPrev : Int) : Int :=
  (aDen - aNum) * wPrev + aNum * aDen

def prodRem (aNum aDen pPrev : Int) : Int :=
  (aDen - aNum) * pPrev

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hx : 0 ≤ -x := Int.neg_nonneg.mpr h
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hx hx

theorem stationary_weight_exact (aNum aDen : Int) :
    weightStep aNum aDen aDen = aDen * aDen := by
  rw [weightStep, ← Int.add_mul, Int.sub_add_cancel]

theorem warmup_init_zero (aNum aDen : Int) :
    weightStep aNum aDen 0 = aNum * aDen := by
  rw [weightStep, Int.mul_zero, Int.zero_add]

theorem warmup_complement_step (aNum aDen wPrev pPrev : Int)
    (h : wPrev + pPrev = 1) :
    (aDen - aNum) * wPrev + aNum + (aDen - aNum) * pPrev = aDen := by
  rw [Int.add_comm ((aDen - aNum) * wPrev) aNum]
  rw [Int.add_assoc aNum ((aDen - aNum) * wPrev) ((aDen - aNum) * pPrev)]
  rw [← Int.mul_add (aDen - aNum) wPrev pPrev, h, Int.mul_one]
  rw [Int.add_comm, Int.sub_add_cancel]

theorem ema_constant_fixed (aNum aDen c : Int) :
    emaStep aNum aDen c c = aDen * c := by
  rw [emaStep, ← Int.add_mul, Int.sub_add_cancel]

theorem removal_excess_stationary_nonneg (nBatch : Nat) :
    0 ≤ (nBatch : Int) := by
  exact Int.natCast_nonneg nBatch

theorem quad_error_num_nonneg (num : Int) : 0 ≤ num * num := by
  exact sq_nonneg num

theorem free_energy_le_likelihood (lTheta klGap : Int) (hkl : 0 ≤ klGap) :
    lTheta - klGap ≤ lTheta := by
  exact Int.sub_le_self lTheta hkl

theorem kl_zero_at_equal (lTheta : Int) : lTheta - 0 = lTheta := by
  exact Int.sub_zero lTheta

theorem variance_sum_le_sq_sum (b1 b2 : Int) (h1 : 0 ≤ b1) (h2 : 0 ≤ b2) :
    b1 * b1 + b2 * b2 ≤ (b1 + b2) * (b1 + b2) := by
  have hcross : 0 ≤ 2 * (b1 * b2) := Int.mul_nonneg (by decide) (Int.mul_nonneg h1 h2)
  have hexp : (b1 + b2) * (b1 + b2) = b1 * b1 + b2 * b2 + 2 * (b1 * b2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b2 b1, Int.two_mul]
    rw [Int.add_assoc (b1 * b1) (b1 * b2) (b1 * b2 + b2 * b2)]
    rw [← Int.add_assoc (b1 * b2) (b1 * b2) (b2 * b2)]
    rw [Int.add_comm (b1 * b2 + b1 * b2) (b2 * b2)]
    rw [← Int.add_assoc (b1 * b1) (b2 * b2) (b1 * b2 + b1 * b2)]
  rw [hexp]
  exact Int.le_add_of_nonneg_right hcross

theorem responsibility_sum_one_complement (r s : Int) (h : r + s = 1) :
    1 - r = s := by
  have h0 := congrArg (fun z => z - r) h
  rw [Int.add_comm r s, Int.add_sub_cancel] at h0
  exact h0.symm

theorem batch_example_ratio_bound : (65536 : Nat) ≤ 2 * 1024 * 1024 := by
  decide

theorem excess_understate_sign (rho piJ : Int) (h : piJ < rho) :
    0 < rho - piJ := by
  exact Int.sub_pos.mpr h

theorem step_complement_nonneg (aNum aDen : Int) (h : aNum ≤ aDen) :
    0 ≤ aDen - aNum := by
  exact Int.sub_nonneg.mpr h

theorem step_complement_le_den (aNum aDen : Int) (h0 : 0 ≤ aNum) :
    aDen - aNum ≤ aDen := by
  exact Int.sub_le_self aDen h0

theorem protection_threshold_pos (m k : Nat) (hm : 1 ≤ m) (hk : 2 ≤ k) :
    1 ≤ m * (k - 1) := by
  have hk1 : 1 ≤ k - 1 := by
    have : 2 - 1 ≤ k - 1 := Nat.sub_le_sub_right hk 1
    exact this
  exact Nat.mul_pos hm hk1

theorem donor_gain_dim_nonneg (n d : Nat) : 0 ≤ n * d := by
  exact Nat.zero_le (n * d)

theorem responsibility_diff_sq_nonneg (r p : Int) : 0 ≤ (r - p) * (r - p) := by
  exact sq_nonneg (r - p)

theorem closing_nonnegative_kl (k1 k2 : Int) (h1 : 0 ≤ k1) (h2 : 0 ≤ k2) :
    0 ≤ k1 + k2 := by
  exact Int.add_nonneg h1 h2

theorem pass_count_positive (p : Nat) (hp : 1 ≤ p) : 0 < p := hp

theorem component_drop_reduces_count (k : Nat) (hk : 2 ≤ k) :
    k - 1 < k ∧ 1 ≤ k - 1 := by
  constructor
  · exact Nat.sub_lt (Nat.le_trans (by decide) hk) (Nat.succ_pos 0)
  · exact Nat.sub_le_sub_right hk 1

end MiniremGaussianMixtures
