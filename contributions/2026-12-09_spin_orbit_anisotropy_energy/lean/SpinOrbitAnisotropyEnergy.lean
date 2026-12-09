/-
  arXiv:2612.10522 — A model study of type-XY spin-orbit torque switching
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SpinOrbitAnisotropyEnergy

def magNormSq (mx my mz : Int) : Int := mx * mx + my * my + mz * mz
def xyBarrier (b0 nx ny : Int) : Int := b0 * (nx - ny)
def dampingDenom (alpha : Int) : Int := 1 + alpha * alpha

theorem mag_norm_sq_nonneg (mx my mz : Int) : 0 <= magNormSq mx my mz := by
  unfold magNormSq
  have sq_nonneg (z : Int) : 0 <= z * z := by
    rcases Int.le_total 0 z with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -z := Int.neg_nonneg_of_nonpos h
      have hs : z * z = (-z) * (-z) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs]; exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (Int.add_nonneg (sq_nonneg mx) (sq_nonneg my)) (sq_nonneg mz)

theorem in_plane_mz_complement (mx2 my2 mz2 tot : Int) (h : mx2 + my2 + mz2 = tot) :
    tot - mz2 = mx2 + my2 := by
  rw [← h]
  have hs : (mx2 + my2 + mz2) - mz2 = (mx2 + my2 + mz2) + -mz2 := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc (mx2 + my2) mz2 (-mz2), Int.add_right_neg, Int.add_zero]

theorem xy_barrier_nonneg {b0 nx ny : Int} (hb : 0 <= b0) (hn : ny <= nx) :
    0 <= xyBarrier b0 nx ny := by
  unfold xyBarrier
  exact Int.mul_nonneg hb (Int.sub_nonneg.mpr hn)

theorem xy_barrier_pos {b0 nx ny : Int} (hb : 0 < b0) (hn : ny < nx) :
    0 < xyBarrier b0 nx ny := by
  unfold xyBarrier
  exact Int.mul_pos hb (Int.sub_pos.mpr hn)

theorem isotropic_xy_barrier_zero (b0 n : Int) : xyBarrier b0 n n = 0 := by
  unfold xyBarrier
  rw [Int.sub_self, Int.mul_zero]

theorem damping_denom_ge_one (alpha : Int) : 1 <= dampingDenom alpha := by
  unfold dampingDenom
  have sq : 0 <= alpha * alpha := by
    rcases Int.le_total 0 alpha with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -alpha := Int.neg_nonneg_of_nonpos h
      have hs : alpha * alpha = (-alpha) * (-alpha) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs]; exact Int.mul_nonneg hn hn
  exact Int.le_add_of_nonneg_right sq

theorem damping_denom_pos (alpha : Int) : 0 < dampingDenom alpha :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (damping_denom_ge_one alpha)

theorem spin_reversal_symm (mx : Int) : (-mx) * (-mx) = mx * mx := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem demag_trace_shift (nx ny c : Int) : (nx + c) - (ny + c) = nx - ny := by
  have ha : (nx + c) - (ny + c) = (nx + c) + -(ny + c) := Int.sub_eq_add_neg
  have hb : nx - ny = nx + -ny := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc nx c (-ny + -c)]
  rw [Int.add_comm (-ny) (-c), ← Int.add_assoc c (-c) (-ny), Int.add_right_neg, Int.zero_add]

theorem anisotropy_energy_scale {e1 e2 k : Int} (he : e1 <= e2) (hk : 0 <= k) :
    e1 * k <= e2 * k := Int.mul_le_mul_of_nonneg_right he hk

theorem torque_comm_add (t1 t2 : Int) : t1 + t2 = t2 + t1 := Int.add_comm t1 t2

theorem zero_field_sot_mul (m : Int) : 0 * m = 0 := Int.zero_mul m

theorem pma_stability_slack {ku kb : Int} (h : kb <= ku) : 0 <= ku - kb := Int.sub_nonneg.mpr h

theorem spin_current_pos {jc : Int} (hj : 1 <= jc) : 0 < jc :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hj

theorem magnetization_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem gyromagnetic_step {s : Int} (hs : 0 <= s) : 0 < s + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hs)

theorem demag_coeff_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem spin_cancel_zero (s : Int) : s + -s = 0 := Int.add_right_neg s

theorem effective_field_sq_pos {h : Int} (hh : 1 <= h) : 0 < h * h := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hh
  exact Int.mul_pos hp hp

theorem sot_switching_chain {e1 e2 cap : Int} (h1 : e1 <= e2) (h2 : e2 <= cap) : e1 <= cap :=
  Int.le_trans h1 h2

end SpinOrbitAnisotropyEnergy
