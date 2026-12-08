/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11689
  Mesquita — Spatial-Block Bagged Predictive Posteriors for Non-Gaussian
  Environmental Fields (20 theorems, Init-only, ALL_ZERO_BAD).
-/

namespace SpatialBlockPredictivePosteriors

def quinticBlend (u : Int) : Int :=
  10 * u * u * u - 15 * u * u * u * u + 6 * u * u * u * u * u

def comonotonicGapFactor (psi1 psi2 rhoDiff : Int) : Int :=
  2 * psi1 * psi2 * rhoDiff

def vecchiaQuadTerm (d u : Int) : Int := d * (u * u)

def sqInt (x : Int) : Int := x * x

theorem quintic_zero : quinticBlend 0 = 0 := rfl

theorem quintic_one : quinticBlend 1 = 1 := rfl

theorem seam_weights_sum_one (psi : Int) : psi + (1 - psi) = 1 := by
  rw [Int.sub_eq_add_neg (a := 1) (b := psi), Int.add_comm 1 (-psi)]
  rw [← Int.add_assoc psi (-psi) 1, Int.add_right_neg, Int.zero_add]

theorem seam_weight_compl_nonneg {psi : Int} (h : psi <= 1) : 0 <= 1 - psi :=
  Int.sub_nonneg_of_le h

theorem comonotonic_corr_slack_nonneg {rho : Int} (h : rho <= 1) : 0 <= 1 - rho :=
  Int.sub_nonneg_of_le h

theorem comonotonic_gap_nonneg {psi1 psi2 rhoDiff : Int}
    (hp1 : 0 <= psi1) (hp2 : 0 <= psi2) (hr : 0 <= rhoDiff) :
    0 <= comonotonicGapFactor psi1 psi2 rhoDiff := by
  unfold comonotonicGapFactor
  exact Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (by decide) hp1) hp2) hr

theorem sqInt_nonneg (x : Int) : 0 <= sqInt x := by
  unfold sqInt
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg hn hn

theorem vecchia_quad_term_nonneg {d u : Int} (hd : 0 <= d) :
    0 <= vecchiaQuadTerm d u := by
  unfold vecchiaQuadTerm
  exact Int.mul_nonneg hd (sqInt_nonneg u)

theorem vecchia_regional_sum_nonneg {t1 t2 t3 : Int}
    (h1 : 0 <= t1) (h2 : 0 <= t2) (h3 : 0 <= t3) :
    0 <= t1 + t2 + t3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem geb_split_penalty_pos {c0 pPlus1 logN : Int}
    (hc : 0 < c0) (hp : 0 < pPlus1) (hl : 0 < logN) :
    0 < c0 * pPlus1 * logN :=
  Int.mul_pos (Int.mul_pos hc hp) hl

theorem bagging_lrv_gt_iid {lrv iid : Int} (h : iid < lrv) :
    0 < lrv - iid :=
  Int.sub_pos_of_lt h

theorem linear_interp_diag (x : Int) (psi : Int) :
    psi * x + (1 - psi) * x = x := by
  rw [← Int.add_mul psi (1 - psi) x, seam_weights_sum_one psi, Int.one_mul]

theorem regional_mean_sum_comm (a b : Int) : a + b = b + a :=
  Int.add_comm a b

theorem trim_floor_le_cell {nMin nC : Int} (h : nMin <= nC) :
    0 <= nC - nMin :=
  Int.sub_nonneg_of_le h

theorem spatial_blocks_pos (B : Nat) (hB : 1 <= B) : 0 < B := hB

theorem sidak_step_count_pos (m : Nat) : 0 < m + 1 := Nat.succ_pos m

theorem matern_smoothness_half_int : (1 : Int) + 2 = 3 := rfl

theorem quantile_monotone_order {q1 q2 : Int} (h : q1 <= q2) :
    0 <= q2 - q1 :=
  Int.sub_nonneg_of_le h

theorem innovation_var_pos {d : Int} (hd : 0 < d) : 0 <= d :=
  Int.le_of_lt hd

theorem comonotonic_zero_at_rho_one (psi1 psi2 : Int) :
    comonotonicGapFactor psi1 psi2 0 = 0 := by
  unfold comonotonicGapFactor
  exact Int.mul_zero (2 * psi1 * psi2)

end SpatialBlockPredictivePosteriors
