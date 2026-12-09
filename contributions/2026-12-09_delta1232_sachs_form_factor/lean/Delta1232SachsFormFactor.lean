namespace Delta1232SachsFormFactor

def mddDenomScaled (r : Int) : Int := (1 + r) * (1 + r) * (4 + r)
def rosenbluthRate (sigM vL rL vT rT : Int) : Int := sigM * (vL * rL + vT * rT)
def respTotal (wQe wDelta wInt : Int) : Int := wQe + wDelta + wInt
def ratioResidual (mDelta c4 mN c3 : Int) : Int := mDelta * c4 + mN * c3

private theorem swap4 (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc, ← Int.add_assoc b c d, Int.add_comm b c, Int.add_assoc c b d, ← Int.add_assoc]

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

theorem thm01_mdd_static_q0 : mddDenomScaled 0 = 4 := by decide

theorem thm02_mdd_denom_pos (hr : 0 ≤ r) : 0 < mddDenomScaled r := by
  dsimp [mddDenomScaled]
  have h1 : 0 < 1 + r := by
    have ha := Int.add_le_add_left hr 1
    rw [Int.add_zero] at ha
    exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ha
  have h4 : 0 < 4 + r := by
    have ha := Int.add_le_add_left hr 4
    rw [Int.add_zero] at ha
    exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 4) ha
  exact Int.mul_pos (Int.mul_pos h1 h1) h4

theorem thm03_mdd_denom_exceeds_static (hr : 0 < r) :
    4 < mddDenomScaled r := by
  dsimp [mddDenomScaled]
  have h1 : 1 < 1 + r := by
    have ha := Int.add_lt_add_left hr 1
    rw [Int.add_zero] at ha
    exact ha
  have h4 : 4 < 4 + r := by
    have ha := Int.add_lt_add_left hr 4
    rw [Int.add_zero] at ha
    exact ha
  have hsq : 1 < (1 + r) * (1 + r) := by
    have hm := Int.mul_lt_mul_of_pos_left h1 (Int.lt_trans (by decide : (0 : Int) < 1) h1)
    rw [Int.mul_one] at hm
    exact Int.lt_trans h1 hm
  have hp : 4 < (1 + r) * (1 + r) * (4 + r) := by
    have hm := Int.mul_lt_mul_of_pos_left h4 (Int.lt_trans (by decide : (0 : Int) < 1) hsq)
    have h44 : 4 < (1 + r) * (1 + r) * 4 := by
      have hm2 := Int.mul_lt_mul_of_pos_right hsq (by decide : (0 : Int) < 4)
      rw [Int.one_mul] at hm2
      exact hm2
    exact Int.lt_trans h44 hm
  exact hp

theorem thm04_mdd_denom_monotone (r1 r2 : Int) (h1 : 0 ≤ r1) (h12 : r1 ≤ r2) :
    mddDenomScaled r1 ≤ mddDenomScaled r2 := by
  dsimp [mddDenomScaled]
  have h2 : 0 ≤ r2 := Int.le_trans h1 h12
  have a1 : 0 ≤ 1 + r1 := Int.add_nonneg (by decide : (0 : Int) ≤ 1) h1
  have a2 : 1 + r1 ≤ 1 + r2 := Int.add_le_add_left h12 1
  have b1 : 0 ≤ 4 + r1 := Int.add_nonneg (by decide : (0 : Int) ≤ 4) h1
  have b2 : 4 + r1 ≤ 4 + r2 := Int.add_le_add_left h12 4
  have sq1 : 0 ≤ (1 + r1) * (1 + r1) := Int.mul_nonneg a1 a1
  have sq2 : (1 + r1) * (1 + r1) ≤ (1 + r2) * (1 + r2) :=
    Int.mul_le_mul a2 a2 a1 (Int.le_trans a1 a2)
  exact Int.mul_le_mul sq2 b2 b1 (Int.le_trans sq1 sq2)

theorem thm05_mdd_linear_lower_bound (r : Int) (hr : 0 ≤ r) :
    4 + 9 * r ≤ mddDenomScaled r := by
  dsimp [mddDenomScaled]
  have hsq : (1 + r) * (1 + r) = 1 + 2 * r + r * r := by
    rw [Int.add_mul, Int.mul_add 1 1 r, Int.mul_add r 1 r, Int.one_mul, Int.one_mul, Int.mul_one]
    have h2r : r + r = 2 * r := by
      have ht : (2 : Int) = 1 + 1 := by decide
      rw [ht, Int.add_mul, Int.one_mul]
    rw [← Int.add_assoc (1 + r) r (r * r), Int.add_assoc 1 r r, h2r]
  rw [hsq, Int.add_mul (1 + 2 * r) (r * r) (4 + r),
      Int.add_mul 1 (2 * r) (4 + r), Int.one_mul,
      Int.mul_add (2 * r) 4 r, Int.mul_add (r * r) 4 r]
  have h24 : 2 * r * 4 = 8 * r := by
    rw [Int.mul_comm (2 * r) 4, ← Int.mul_assoc 4 2 r]
    rfl
  rw [h24, ← Int.add_assoc (4 + r) (8 * r) (2 * r * r), Int.add_assoc 4 r (8 * r)]
  have h18 : r + 8 * r = 9 * r := (by
    have h9 : (9 : Int) = 1 + 8 := by decide
    rw [h9, Int.add_mul, Int.one_mul] : 9 * r = r + 8 * r).symm
  rw [h18]
  have hrem : 0 ≤ 2 * r * r + (r * r * 4 + r * r * r) := by
    have t1 : 0 ≤ 2 * r * r := by
      rw [Int.mul_assoc 2 r r]
      exact Int.mul_nonneg (by decide : (0 : Int) ≤ 2) (sq_nonneg r)
    have t2 : 0 ≤ r * r * 4 := Int.mul_nonneg (sq_nonneg r) (by decide : (0 : Int) ≤ 4)
    have t3 : 0 ≤ r * r * r := Int.mul_nonneg (sq_nonneg r) hr
    exact Int.add_nonneg t1 (Int.add_nonneg t2 t3)
  rw [Int.add_assoc (4 + 9 * r) (2 * r * r) (r * r * 4 + r * r * r)]
  have ha := Int.add_le_add_left hrem (4 + 9 * r)
  rw [Int.add_zero] at ha
  exact ha

theorem thm06_c4_c3_ratio_zero_residual (mDelta mN k : Int) :
    ratioResidual mDelta (-mN * k) mN (mDelta * k) = 0 := by
  dsimp [ratioResidual]
  rw [Int.neg_mul, Int.mul_neg, ← Int.mul_assoc mDelta mN k, ← Int.mul_assoc mN mDelta k,
      Int.mul_comm mDelta mN, Int.add_left_neg]

theorem thm07_c4_neg_sign (mDelta mN c4 c3 : Int) (hmN : 0 < mN) (hmD : 0 < mDelta) (hc3 : 0 < c3)
    (hres : mDelta * c4 + mN * c3 = 0) :
    mDelta * c4 < 0 := by
  have hp := Int.mul_pos hmN hc3
  have _ := hmD
  have hneg := Int.neg_lt_neg hp
  rw [Int.neg_zero] at hneg
  have hsub := Int.add_lt_add_left hneg (mDelta * c4)
  have h0 : mDelta * c4 + -(mN * c3) < mDelta * c4 := by
    have hb := Int.add_lt_add_left hneg (mDelta * c4)
    rw [Int.add_zero] at hb
    exact hb
  have _ := h0
  have heq : mDelta * c4 = -(mN * c3) := by
    have ha := congrArg (fun z => z - mN * c3) hres
    have s1 : mDelta * c4 + mN * c3 - mN * c3 = mDelta * c4 + mN * c3 + -(mN * c3) := Int.sub_eq_add_neg
    rw [s1, Int.add_assoc, Int.add_right_neg, Int.add_zero, Int.zero_sub] at ha
    exact ha
  rw [heq]
  exact hneg

theorem thm08_c4_magnitude_suppressed (mDelta mN absC3 absC4 : Int)
    (hm : mN < mDelta) (hc4 : 0 < absC4) (heq : mDelta * absC4 = mN * absC3) :
    mN * absC4 < mN * absC3 := by
  rw [← heq]
  exact Int.mul_lt_mul_of_pos_right hm hc4

theorem thm09_rosenbluth_nonneg (hsig : 0 ≤ sigM) (hvl : 0 ≤ vL) (hrl : 0 ≤ rL)
    (hvt : 0 ≤ vT) (hrt : 0 ≤ rT) :
    0 ≤ rosenbluthRate sigM vL rL vT rT := by
  dsimp [rosenbluthRate]
  exact Int.mul_nonneg hsig (Int.add_nonneg (Int.mul_nonneg hvl hrl) (Int.mul_nonneg hvt hrt))

theorem thm10_rosenbluth_additive_decomp (sigM vL vT l1 l2 t1 t2 : Int) :
    rosenbluthRate sigM vL (l1 + l2) vT (t1 + t2) =
      rosenbluthRate sigM vL l1 vT t1 + rosenbluthRate sigM vL l2 vT t2 := by
  dsimp [rosenbluthRate]
  rw [Int.mul_add vL l1 l2, Int.mul_add vT t1 t2,
      swap4 (vL * l1) (vL * l2) (vT * t1) (vT * t2), Int.mul_add sigM]

theorem thm11_resp_additive_comm (wQe wDelta wInt : Int) :
    respTotal wQe wDelta wInt = respTotal wDelta wQe wInt := by
  dsimp [respTotal]
  rw [Int.add_comm wQe wDelta]

theorem thm12_resp_nonneg_of_diag_pos (hq : 0 ≤ wQe) (hd : 0 ≤ wDelta) (hi : 0 ≤ wInt) :
    0 ≤ respTotal wQe wDelta wInt := by
  dsimp [respTotal]
  exact Int.add_nonneg (Int.add_nonneg hq hd) hi

theorem thm13_rosenbluth_monotone_rL (sigM vL vT rT r1 r2 : Int)
    (hsig : 0 ≤ sigM) (hvl : 0 ≤ vL) (hr : r1 ≤ r2) :
    rosenbluthRate sigM vL r1 vT rT ≤ rosenbluthRate sigM vL r2 vT rT := by
  dsimp [rosenbluthRate]
  exact Int.mul_le_mul_of_nonneg_left
    (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hr hvl) (vT * rT)) hsig

theorem thm14_rosenbluth_monotone_rT (sigM vL rL vT t1 t2 : Int)
    (hsig : 0 ≤ sigM) (hvt : 0 ≤ vT) (ht : t1 ≤ t2) :
    rosenbluthRate sigM vL rL vT t1 ≤ rosenbluthRate sigM vL rL vT t2 := by
  dsimp [rosenbluthRate]
  exact Int.mul_le_mul_of_nonneg_left
    (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left ht hvt) (vL * rL)) hsig

theorem thm15_delta_pure_zero_qe_int (wDelta : Int) :
    respTotal 0 wDelta 0 = wDelta := by
  dsimp [respTotal]
  rw [Int.zero_add, Int.add_zero]

theorem thm16_c5v_decoupled_vanishes (q : Int) : 0 * q = 0 := Int.zero_mul q

theorem thm17_c4_vanishes_if_c3_zero (mDelta mN : Int) :
    ratioResidual mDelta 0 mN 0 = 0 := by
  dsimp [ratioResidual]
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem thm18_mdd_factor_symm (r : Int) :
    (1 + r) * (4 + r) * (1 + r) = mddDenomScaled r := by
  dsimp [mddDenomScaled]
  rw [Int.mul_comm ((1 + r) * (4 + r)) (1 + r), ← Int.mul_assoc (1 + r) (1 + r) (4 + r)]

theorem thm19_rosenbluth_zero_sigma (vL rL vT rT : Int) :
    rosenbluthRate 0 vL rL vT rT = 0 := by
  dsimp [rosenbluthRate]
  exact Int.zero_mul (vL * rL + vT * rT)

theorem thm20_c3_monotone_at_q0 (c1 c2 : Int) (h : c1 ≤ c2) :
    4 * c1 ≤ 4 * c2 :=
  Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) ≤ 4)

end Delta1232SachsFormFactor
