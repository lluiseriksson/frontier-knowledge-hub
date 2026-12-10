-- LondonDispersionMultipolar.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09914

namespace LondonDispersionMultipolar

def mp2Term (x y : Int) : Int := x * (2 * x - y)

def mp2PairSum (x y : Int) : Int := mp2Term x y + mp2Term y x

def orbGap (ea eb ei ej : Int) : Int := ea + eb - ei - ej

def quadPoleTrace (r2 rx2 ry2 rz2 : Int) : Int :=
  (r2 - 3 * rx2) + (r2 - 3 * ry2) + (r2 - 3 * rz2)

def vTotal (vee ven vne vnn : Int) : Int := vee + ven + vne + vnn

theorem mp2PairSum_decomp (x y : Int) :
    mp2PairSum x y = (x - y) * (x - y) + x * x + y * y := by
  dsimp [mp2PairSum, mp2Term]
  have hs : (x - y) * (x - y) = x * x + y * y + -(2 * x * y) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have h2 : 2 * x * y = x * y + y * x := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm y x]
    rw [h2, Int.neg_add]
    ac_rfl
  rw [hs, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.mul_add, Int.mul_add, Int.mul_neg, Int.mul_neg]
  have hx : x * (2 * x) = x * x + x * x := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.mul_add]
  have hy : y * (2 * y) = y * y + y * y := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.mul_add]
  have hxy : -(x * y) + -(y * x) = -(2 * x * y) := by
    have h2 : 2 * x * y = x * y + y * x := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm y x]
    rw [h2, Int.neg_add]
  rw [hx, hy]
  have ha : x * x + x * x + -(x * y) + (y * y + y * y + -(y * x)) =
      (x * x + y * y + (-(x * y) + -(y * x))) + x * x + y * y := by ac_rfl
  rw [ha, hxy]

theorem mp2PairSum_symm (x y : Int) :
    mp2PairSum y x = mp2PairSum x y := by
  dsimp [mp2PairSum]
  rw [Int.add_comm]

theorem mp2PairSum_diag (x : Int) :
    mp2PairSum x x = 2 * (x * x) := by
  rw [mp2PairSum_decomp, Int.sub_self, Int.mul_zero, Int.zero_add]
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]

theorem mp2PairSum_nonneg (x y : Int) :
    0 <= mp2PairSum x y := by
  rw [mp2PairSum_decomp]
  have sq_nn : ∀ t : Int, 0 <= t * t := fun t => by
    if h : 0 <= t then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (Int.add_nonneg (sq_nn (x - y)) (sq_nn x)) (sq_nn y)

theorem mp2PairSum_scale (k x y : Int) :
    mp2PairSum (k * x) (k * y) = (k * k) * mp2PairSum x y := by
  rw [mp2PairSum_decomp, mp2PairSum_decomp, ← Int.mul_sub]
  have hm : ∀ t : Int, (k * t) * (k * t) = (k * k) * (t * t) := fun t => by ac_rfl
  rw [hm (x - y), hm x, hm y, Int.mul_add, Int.mul_add]

theorem mp2Term_uchf_pure (x : Int) :
    mp2Term x 0 = 2 * (x * x) := by
  dsimp [mp2Term]
  rw [Int.sub_zero]
  ac_rfl

theorem mp2Term_uchf_nonneg (x : Int) :
    0 <= mp2Term x 0 := by
  rw [mp2Term_uchf_pure]
  have hnn : 0 <= x * x := by
    if h : 0 <= x then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - x := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.mul_nonneg (by decide : (0 : Int) <= 2) hnn

theorem orbGap_eq_sum (ea eb ei ej : Int) :
    orbGap ea eb ei ej = (ea - ei) + (eb - ej) := by
  dsimp [orbGap]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  ac_rfl

theorem orbGap_pos (ea eb ei ej : Int) (ha : ei < ea) (hb : ej < eb) :
    0 < orbGap ea eb ei ej := by
  rw [orbGap_eq_sum]
  exact Int.add_pos (Int.sub_pos.mpr ha) (Int.sub_pos.mpr hb)

theorem orbGap_nonneg (ea eb ei ej : Int) (ha : ei <= ea) (hb : ej <= eb) :
    0 <= orbGap ea eb ei ej := by
  rw [orbGap_eq_sum]
  exact Int.add_nonneg (Int.sub_nonneg.mpr ha) (Int.sub_nonneg.mpr hb)

theorem orbGap_swap (ea eb ei ej : Int) :
    orbGap eb ea ej ei = orbGap ea eb ei ej := by
  rw [orbGap_eq_sum, orbGap_eq_sum, Int.add_comm]

theorem orbGap_monotone_virt (ea1 ea2 eb ei ej : Int) (h : ea1 <= ea2) :
    orbGap ea1 eb ei ej <= orbGap ea2 eb ei ej := by
  rw [orbGap_eq_sum, orbGap_eq_sum]
  have hsub : ea1 - ei <= ea2 - ei := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    exact Int.add_le_add_right h (-ei)
  exact Int.add_le_add_right hsub (eb - ej)

theorem orbGap_antitone_occ (ea eb ei1 ei2 ej : Int) (h : ei1 <= ei2) :
    orbGap ea eb ei2 ej <= orbGap ea eb ei1 ej := by
  rw [orbGap_eq_sum, orbGap_eq_sum]
  have hsub : ea - ei2 <= ea - ei1 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    exact Int.add_le_add_left (Int.neg_le_neg h) ea
  exact Int.add_le_add_right hsub (eb - ej)

theorem quadPoleTrace_zero_of_norm2 (rx ry rz : Int) :
    quadPoleTrace (rx * rx + ry * ry + rz * rz) (rx * rx) (ry * ry) (rz * rz) = 0 := by
  dsimp [quadPoleTrace]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have h3 : ∀ t : Int, t + t + t = 3 * t := fun t => by
    have c3 : (3 : Int) = 1 + 1 + 1 := rfl
    rw [c3, Int.add_mul, Int.add_mul, Int.one_mul]
  have ha : rx * rx + ry * ry + rz * rz + -(3 * (rx * rx)) +
      (rx * rx + ry * ry + rz * rz + -(3 * (ry * ry))) +
      (rx * rx + ry * ry + rz * rz + -(3 * (rz * rz))) =
      (rx * rx + rx * rx + rx * rx + -(3 * (rx * rx))) +
      (ry * ry + ry * ry + ry * ry + -(3 * (ry * ry))) +
      (rz * rz + rz * rz + rz * rz + -(3 * (rz * rz))) := by ac_rfl
  rw [ha, h3 (rx * rx), h3 (ry * ry), h3 (rz * rz), Int.add_right_neg, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem quadPoleTrace_scale (k r2 rx2 ry2 rz2 : Int) :
    quadPoleTrace (k * r2) (k * rx2) (k * ry2) (k * rz2) =
      k * quadPoleTrace r2 rx2 ry2 rz2 := by
  dsimp [quadPoleTrace]
  have hm : ∀ x : Int, 3 * (k * x) = k * (3 * x) := fun x => by ac_rfl
  rw [hm rx2, hm ry2, hm rz2, Int.mul_add, Int.mul_add, Int.mul_sub, Int.mul_sub, Int.mul_sub]

theorem vTotal_symm_en (vee ven vne vnn : Int) :
    vTotal vee ven vne vnn = vTotal vee vne ven vnn := by
  dsimp [vTotal]
  ac_rfl

theorem vTotal_antisym_flip (v : Int) :
    vTotal v (-v) (-v) v = 0 := by
  dsimp [vTotal]
  have ha : v + -v + -v + v = (v + -v) + (-v + v) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem multipole_monopole_cancel (nA eA nB eB : Int) (hA : nA = eA) :
    (nA - eA) * (nB - eB) = 0 := by
  rw [hA, Int.sub_self, Int.zero_mul]

theorem dispEnergy_uchf_nonpos (c1 c2 : Int) :
    -(c1 * c1 + c2 * c2) <= 0 := by
  have sq_nn : ∀ t : Int, 0 <= t * t := fun t => by
    if h : 0 <= t then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  have hsum : 0 <= c1 * c1 + c2 * c2 := Int.add_nonneg (sq_nn c1) (sq_nn c2)
  exact Int.neg_nonpos_of_nonneg hsum

theorem mp2_same_vs_opp_bound (x y : Int) :
    (x - y) * (x - y) <= mp2PairSum x y := by
  rw [mp2PairSum_decomp]
  have sq_nn : ∀ t : Int, 0 <= t * t := fun t => by
    if h : 0 <= t then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  have h0 : (x - y) * (x - y) + 0 <= (x - y) * (x - y) + (x * x + y * y) :=
    Int.add_le_add_left (Int.add_nonneg (sq_nn x) (sq_nn y)) ((x - y) * (x - y))
  rw [Int.add_zero, ← Int.add_assoc] at h0
  exact h0

end LondonDispersionMultipolar
