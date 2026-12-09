/-
  arXiv:2612.10699 — TanField: Local Geometric Reference Fields & Anomaly Energy
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace TanfieldEnvelopeEnergy

def energySq (d w wi th : Int) : Int := d * d + w * w + (wi * th) * (wi * th)
def envMin2 (e1 e2 : Int) : Int := min e1 e2
def sigmaClamp (q fl : Int) : Int := max q fl

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem energy_sq_nonneg (d w wi th : Int) : 0 <= energySq d w wi th := by
  unfold energySq
  exact Int.add_nonneg (Int.add_nonneg (sq_nonneg d) (sq_nonneg w)) (sq_nonneg (wi * th))

theorem energy_sq_ge_dist (d w wi th : Int) : d * d <= energySq d w wi th := by
  unfold energySq
  rw [Int.add_assoc]
  exact Int.le_add_of_nonneg_right (Int.add_nonneg (sq_nonneg w) (sq_nonneg (wi * th)))

theorem energy_sq_ge_perp (d w wi th : Int) : w * w <= energySq d w wi th := by
  unfold energySq
  exact Int.le_trans (Int.le_add_of_nonneg_left (sq_nonneg d)) (Int.le_add_of_nonneg_right (sq_nonneg (wi * th)))

theorem energy_sq_ge_ang (d w wi th : Int) : (wi * th) * (wi * th) <= energySq d w wi th := by
  unfold energySq
  exact Int.le_add_of_nonneg_left (Int.add_nonneg (sq_nonneg d) (sq_nonneg w))

theorem energy_sq_zero_exact : energySq 0 0 0 0 = 0 := rfl

theorem env_min_le_left (e1 e2 : Int) : envMin2 e1 e2 <= e1 := Int.min_le_left e1 e2

theorem env_min_le_right (e1 e2 : Int) : envMin2 e1 e2 <= e2 := Int.min_le_right e1 e2

theorem env_min_comm (e1 e2 : Int) : envMin2 e1 e2 = envMin2 e2 e1 := Int.min_comm e1 e2

theorem env_min_idem (e : Int) : envMin2 e e = e := Int.min_self e

theorem env_min_nonneg {e1 e2 : Int} (h1 : 0 <= e1) (h2 : 0 <= e2) :
    0 <= envMin2 e1 e2 := Int.le_min.mpr ⟨h1, h2⟩

theorem env_min_monotone {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    envMin2 a1 b1 <= envMin2 a2 b2 := by
  unfold envMin2
  exact Int.le_min.mpr ⟨Int.le_trans (Int.min_le_left a1 b1) ha, Int.le_trans (Int.min_le_right a1 b1) hb⟩

theorem sigma_ge_floor (q fl : Int) : fl <= sigmaClamp q fl := Int.le_max_right q fl

theorem sigma_ge_quantile (q fl : Int) : q <= sigmaClamp q fl := Int.le_max_left q fl

theorem sigma_monotone_q {q1 q2 fl : Int} (h : q1 <= q2) :
    sigmaClamp q1 fl <= sigmaClamp q2 fl := by
  unfold sigmaClamp
  exact Int.max_le.mpr ⟨Int.le_trans h (Int.le_max_left q2 fl), Int.le_max_right q2 fl⟩

theorem sigma_below_floor_attains {q fl : Int} (h : q <= fl) :
    sigmaClamp q fl = fl := Int.max_eq_right h

theorem sigma_above_floor_attains {q fl : Int} (h : fl <= q) :
    sigmaClamp q fl = q := Int.max_eq_left h

theorem tan_normal_scale_inv (d w th : Int) :
    energySq (-d) (-w) 1 (-th) = energySq d w 1 th := by
  unfold energySq
  rw [Int.one_mul, Int.one_mul, Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem anomaly_threshold_split {e tau : Int} (h : tau < e) : 0 < e - tau :=
  Int.sub_pos.mpr h

theorem centroid_bound_add {cx cy r2 : Int} (_hx : cx * cx <= r2) (_hy : 0 <= cy * cy) (h : cx * cx + cy * cy <= r2) :
    cy * cy <= r2 := Int.le_trans (Int.le_add_of_nonneg_left (sq_nonneg cx)) h

theorem envelope_soundness_chain {eMin eK tau : Int} (h1 : eMin <= eK) (h2 : eK <= tau) :
    eMin <= tau := Int.le_trans h1 h2

end TanfieldEnvelopeEnergy
