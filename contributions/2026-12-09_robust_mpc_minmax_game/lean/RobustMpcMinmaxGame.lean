/-
  arXiv:2612.10691 — Robust MPC Design for Uncertain Systems: A Game Theory Approach
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace RobustMpcMinmaxGame

def mpcCost (stageX stageU termX : Int) : Int := stageX + stageU + termX
def schurMargin (lam mu mSq : Int) : Int := lam - mu * mSq

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem mpc_cost_nonneg {sx su tx : Int} (hx : 0 <= sx) (hu : 0 <= su) (ht : 0 <= tx) :
    0 <= mpcCost sx su tx := by
  unfold mpcCost
  exact Int.add_nonneg (Int.add_nonneg hx hu) ht

theorem mpc_cost_ge_stage_x {sx su tx : Int} (hu : 0 <= su) (ht : 0 <= tx) :
    sx <= mpcCost sx su tx := by
  unfold mpcCost
  rw [Int.add_assoc]
  exact Int.le_add_of_nonneg_right (Int.add_nonneg hu ht)

theorem mpc_cost_ge_stage_u {sx su tx : Int} (hx : 0 <= sx) (ht : 0 <= tx) :
    su <= mpcCost sx su tx := by
  unfold mpcCost
  exact Int.le_trans (Int.le_add_of_nonneg_left hx) (Int.le_add_of_nonneg_right ht)

theorem mpc_cost_ge_term_x {sx su tx : Int} (hx : 0 <= sx) (hu : 0 <= su) :
    tx <= mpcCost sx su tx := by
  unfold mpcCost
  exact Int.le_add_of_nonneg_left (Int.add_nonneg hx hu)

theorem mpc_cost_monotone {x1 x2 u1 u2 t1 t2 : Int} (hx : x1 <= x2) (hu : u1 <= u2) (ht : t1 <= t2) :
    mpcCost x1 u1 t1 <= mpcCost x2 u2 t2 := by
  unfold mpcCost
  exact Int.add_le_add (Int.add_le_add hx hu) ht

theorem quad_term_nonneg (q x : Int) (hq : 0 <= q) : 0 <= q * (x * x) :=
  Int.mul_nonneg hq (sq_nonneg x)

theorem schur_margin_pos {lam mu mSq : Int} (h : mu * mSq < lam) :
    0 < schurMargin lam mu mSq := by
  unfold schurMargin
  exact Int.sub_pos.mpr h

theorem schur_monotone_lam {l1 l2 mu mSq : Int} (h : l1 <= l2) :
    schurMargin l1 mu mSq <= schurMargin l2 mu mSq := by
  unfold schurMargin
  have h1 : l1 - mu * mSq = l1 + -(mu * mSq) := Int.sub_eq_add_neg
  have h2 : l2 - mu * mSq = l2 + -(mu * mSq) := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_right h (-(mu * mSq))

theorem schur_antitone_mu {lam mu1 mu2 mSq : Int} (hmu : mu1 <= mu2) (hm : 0 <= mSq) :
    schurMargin lam mu2 mSq <= schurMargin lam mu1 mSq := by
  unfold schurMargin
  have hmul := Int.mul_le_mul_of_nonneg_right hmu hm
  have h1 : lam - mu2 * mSq = lam + -(mu2 * mSq) := Int.sub_eq_add_neg
  have h2 : lam - mu1 * mSq = lam + -(mu1 * mSq) := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_left (Int.neg_le_neg hmul) lam

theorem minimax_saddle_sandwich {jLow jSaddle jHigh : Int}
    (h1 : jLow <= jSaddle) (h2 : jSaddle <= jHigh) :
    jLow <= jHigh := Int.le_trans h1 h2

theorem minimax_weak_duality_gap {vMaxMin vMinMax : Int} (h : vMaxMin <= vMinMax) :
    0 <= vMinMax - vMaxMin := Int.sub_nonneg.mpr h

theorem uncertainty_radius_nonneg (m d e : Int) (hm : 0 <= m) (hd : 0 <= d) (he : 0 <= e) :
    0 <= m * d * e := Int.mul_nonneg (Int.mul_nonneg hm hd) he

theorem uncertainty_zero_nominal (m e : Int) : m * 0 * e = 0 := by
  rw [Int.mul_zero m, Int.zero_mul e]

theorem nash_regret_nonneg {jBest jActual : Int} (h : jBest <= jActual) :
    0 <= jActual - jBest := Int.sub_nonneg.mpr h

theorem lyap_terminal_decay {vNow vNext qTerm : Int} (h : vNext + qTerm <= vNow) (hq : 0 <= qTerm) :
    vNext <= vNow := Int.le_trans (Int.le_add_of_nonneg_right hq) h

theorem horizon_extend_cost_mono {jN qNext : Int} (hq : 0 <= qNext) :
    jN <= jN + qNext := Int.le_add_of_nonneg_right hq

theorem polytope_margin_nonneg {g fu : Int} (h : fu <= g) : 0 <= g - fu :=
  Int.sub_nonneg.mpr h

theorem penalty_inv_pos {mu : Int} (h : 1 <= mu) : 0 < mu :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) h

theorem augmented_slack_zero (x : Int) : x - x = 0 := Int.sub_self x

theorem robust_mpc_stability_chain {j0 j1 j2 : Int} (h1 : j2 <= j1) (h2 : j1 <= j0) :
    j2 <= j0 := Int.le_trans h1 h2

end RobustMpcMinmaxGame
