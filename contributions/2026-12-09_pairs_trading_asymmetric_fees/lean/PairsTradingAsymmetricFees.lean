/-
  arXiv:2612.10380 — Corners of Free Boundaries in Pairs Trading with Asymmetric Fees
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PairsTradingAsymmetricFees

def roundTripUnwind (qp qm : Int) : Int := -(qp + qm)
def flipFeeCost (q p : Int) : Int := q + p
def horizonTau (tCap tNow : Int) : Int := tCap - tNow

theorem unwind_pair_negative (x qp qm : Int) (hqp : 0 < qp) (hqm : 0 <= qm) :
    (x - qp) + (-x - qm) < 0 := by
  have hs1 : x - qp = x + -qp := Int.sub_eq_add_neg
  have hs2 : -x - qm = -x + -qm := Int.sub_eq_add_neg
  rw [hs1, hs2, Int.add_assoc x (-qp) (-x + -qm), Int.add_comm (-qp) (-x + -qm)]
  rw [Int.add_assoc (-x) (-qm) (-qp), ← Int.add_assoc x (-x) (-qm + -qp), Int.add_right_neg, Int.zero_add]
  have hp : 0 < qp + qm := Int.lt_of_lt_of_le hqp (Int.le_add_of_nonneg_right hqm)
  rw [← Int.neg_add]
  have hn : -(qm + qp) < -0 := Int.neg_lt_neg (Int.add_comm qp qm ▸ hp)
  rw [Int.neg_zero] at hn
  exact hn

theorem flip_fee_pos {q p : Int} (hq : 0 < q) (hp : 0 < p) : 0 < flipFeeCost q p :=
  Int.add_pos hq hp

theorem flip_fee_comm (q p : Int) : flipFeeCost q p = flipFeeCost p q := Int.add_comm q p

theorem horizon_tau_nonneg {tCap tNow : Int} (h : tNow <= tCap) :
    0 <= horizonTau tCap tNow := Int.sub_nonneg.mpr h

theorem terminal_tau_zero (tCap : Int) : horizonTau tCap tCap = 0 := Int.sub_self tCap

theorem fee_roundtrip_strict_pos {p q : Int} (hp : 0 < p) (hq : 0 < q) : 0 < p + q :=
  Int.add_pos hp hq

theorem spread_vol_pos {nu : Int} (hn : 1 <= nu) : 0 < nu :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn

theorem boundary_shift_invar (b1 b2 c : Int) : (b1 + c) - (b2 + c) = b1 - b2 := by
  have ha : (b1 + c) - (b2 + c) = (b1 + c) + -(b2 + c) := Int.sub_eq_add_neg
  have hb : b1 - b2 = b1 + -b2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc b1 c (-b2 + -c)]
  rw [Int.add_comm (-b2) (-c), ← Int.add_assoc c (-c) (-b2), Int.add_right_neg, Int.zero_add]

theorem spread_sq_even (x : Int) : (-x) * (-x) = x * x := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem value_partition_split (cont ex tot : Int) (h : cont + ex = tot) (he : 0 <= ex) :
    cont <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right he

theorem lipschitz_growth_scale {x1 x2 c : Int} (hx : x1 <= x2) (hc : 0 <= c) :
    x1 * c <= x2 * c := Int.mul_le_mul_of_nonneg_right hx hc

theorem zero_regime_fee_diag : (0 : Int) * 1 = 0 := Int.zero_mul 1

theorem grid_mesh_step {m : Int} (hm : 0 <= m) : 0 < m + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hm)

theorem hedging_cancel_zero (x : Int) : x + -x = 0 := Int.add_right_neg x

theorem regime_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem obstacle_gap_nonneg {v h : Int} (hle : h <= v) : 0 <= v - h := Int.sub_nonneg.mpr hle

theorem hidden_state_sq_pos {s : Int} (hs : 1 <= s) : 0 < s * s := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hs
  exact Int.mul_pos hp hp

theorem corner_angle_gap {a b : Int} (h : a < b) : 0 < b - a := Int.sub_pos.mpr h

theorem roundtrip_unwind_neg_nonpos {qp qm : Int} (hq1 : 0 <= qp) (hq2 : 0 <= qm) :
    roundTripUnwind qp qm <= 0 := by
  unfold roundTripUnwind
  exact Int.neg_nonpos_of_nonneg (Int.add_nonneg hq1 hq2)

theorem free_boundary_chain {b1 b2 b3 : Int} (h1 : b1 <= b2) (h2 : b2 <= b3) :
    b1 <= b3 := Int.le_trans h1 h2

end PairsTradingAsymmetricFees
