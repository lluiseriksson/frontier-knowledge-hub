/-
  alphaXiv:2612.integral-diagonal-tensors (DOI:10.5281/zenodo.24992334)
  Fahad Alasmari — A Local-Global Principle for Integral Diagonal Tensors and Their Finite Copy Complexity
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace IntegralDiagonalTensors

def localGlobalBound (d r : Int) : Int := (d - 1) * (r - 1) + 2
def bezoutDet (u v a b : Int) : Int := u * a + v * b
def dpStep (s k w1 w0 : Int) : Int := s * w1 + (k - s + 1) * w0

theorem local_global_threshold_ge_two {d r : Int} (hd : 2 <= d) (hr : 1 <= r) :
    2 <= localGlobalBound d r := by
  unfold localGlobalBound
  have hd1 : 0 <= d - 1 := Int.sub_nonneg.mpr (Int.le_trans (by decide : (1 : Int) <= 2) hd)
  have hr1 : 0 <= r - 1 := Int.sub_nonneg.mpr hr
  exact Int.le_add_of_nonneg_left (Int.mul_nonneg hd1 hr1)

theorem threshold_order3_eval (r : Int) :
    localGlobalBound 3 r = 2 * r := by
  unfold localGlobalBound
  have h3 : (3 - 1 : Int) = 2 := rfl
  rw [h3, Int.mul_sub 2 r 1, Int.mul_one]
  have hs : 2 * r - 2 = 2 * r + -(2 : Int) := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc (2 * r) (-(2 : Int)) 2, Int.add_left_neg, Int.add_zero]

theorem threshold_exceeds_vandermonde {d r m : Int} (hm : localGlobalBound d r <= m) :
    (d - 1) * (r - 1) + 1 < m := by
  unfold localGlobalBound at hm
  have h12 : (d - 1) * (r - 1) + 1 < (d - 1) * (r - 1) + 2 := by
    have hlt : (1 : Int) < 2 := by decide
    exact Int.add_lt_add_left hlt _
  exact Int.lt_of_lt_of_le h12 hm

theorem corollary1_3_size_gap (d r : Int) :
    localGlobalBound d r + (d - 3) = (d - 1) * r := by
  unfold localGlobalBound
  rw [Int.mul_sub (d - 1) r 1, Int.mul_one]
  have hs1 : (d - 1) * r - (d - 1) = (d - 1) * r + -(d - 1) := Int.sub_eq_add_neg
  have hs2 : d - 1 = d + -(1 : Int) := Int.sub_eq_add_neg
  have hs3 : d - 3 = d + -(3 : Int) := Int.sub_eq_add_neg
  rw [hs1, Int.add_assoc ((d - 1) * r) (-(d - 1)) 2, Int.add_assoc ((d - 1) * r) (-(d - 1) + 2) (d - 3)]
  have hzero : -(d - 1) + 2 + (d - 3) = 0 := by
    rw [hs2, hs3, Int.neg_add, Int.neg_neg, Int.add_assoc (-d) 1 2]
    have h12 : (1 + 2 : Int) = 3 := rfl
    rw [h12, Int.add_assoc (-d) 3 (d + -3), ← Int.add_assoc 3 d (-3)]
    rw [Int.add_comm 3 d, Int.add_assoc d 3 (-3), Int.add_right_neg, Int.add_zero, Int.add_left_neg]
  rw [hzero, Int.add_zero]

theorem example3_1_entry_000 :
    30 * 1848077 * (-77) * (-77) + 154 * (-1961726) * 91 * 91 +
      273 * 9312495 * 45 * 45 + 715 * (-3210696) * 36 * 36 = 1 := by
  decide

theorem example3_1_entry_001 :
    30 * 1848077 * (-77) * 78 + 154 * (-1961726) * 91 * (-90) +
      273 * 9312495 * 45 * (-44) + 715 * (-3210696) * 36 * (-35) = 0 := by
  decide

theorem example3_1_entry_111 :
    30 * 126529 * 78 * 78 + 154 * (-134310) * (-90) * (-90) +
      273 * 637582 * (-44) * (-44) + 715 * (-219821) * (-35) * (-35) = 1 := by
  decide

theorem bezout_d2_entry_00 (u v a b : Int) (h : bezoutDet u v a b = 1) :
    u * a * 1 + v * b * 1 = 1 := by
  rw [Int.mul_one, Int.mul_one]
  exact h

theorem bezout_d2_entry_01 (u v a b : Int) :
    u * a * (-v * b) + v * b * (u * a) = 0 := by
  rw [Int.neg_mul v b, Int.mul_neg (u * a) (v * b), Int.mul_comm (u * a) (v * b), Int.add_left_neg]

theorem bezout_d2_entry_10 (a b : Int) :
    (-b) * a * 1 + a * b * 1 = 0 := by
  rw [Int.mul_one, Int.mul_one, Int.neg_mul b a, Int.mul_comm b a, Int.add_left_neg]

theorem bezout_d2_entry_11 (u v a b : Int) (h : bezoutDet u v a b = 1) :
    (-b) * a * (-v * b) + a * b * (u * a) = a * b := by
  have heq : (-b) * a * (-v * b) + a * b * (u * a) = (a * b) * bezoutDet u v a b := by
    unfold bezoutDet
    rw [Int.neg_mul b a, Int.mul_comm b a, Int.neg_mul (a * b) (-v * b)]
    rw [Int.neg_mul v b, Int.mul_neg (a * b) (v * b), Int.neg_neg]
    rw [Int.mul_add (a * b) (u * a) (v * b)]
    exact Int.add_comm ((a * b) * (v * b)) ((a * b) * (u * a))
  rw [heq, h, Int.mul_one]

theorem compl_bitmask_min_le (w n : Int) : min w (n - w) <= w :=
  Int.min_le_left w (n - w)

theorem copy_cost_ordered {cLoc c cPack : Int} (h1 : cLoc <= c) (h2 : c <= cPack) :
    cLoc <= cPack := Int.le_trans h1 h2

theorem pair_routing_disjoint_deg {s1 s2 k : Int} (h : s1 + s2 <= k) : s1 <= k - s2 := by
  have hs := Int.sub_le_sub_right h s2
  rw [Int.add_sub_cancel s1 s2] at hs
  exact hs

theorem thm1_5_excess_coeff_id (k : Int) :
    2 * (k - 1) + (k - 1) * (k - 2) = k * (k - 1) := by
  rw [Int.mul_comm 2 (k - 1), ← Int.mul_add (k - 1) 2 (k - 2)]
  have h2k : 2 + (k - 2) = k := by
    have hs : k - 2 = k + -(2 : Int) := Int.sub_eq_add_neg
    rw [hs, Int.add_comm k (-(2 : Int)), ← Int.add_assoc 2 (-(2 : Int)) k, Int.add_right_neg, Int.zero_add]
  rw [h2k, Int.mul_comm (k - 1) k]

theorem dp_step_nonneg {s k w1 w0 : Int} (hs : 0 <= s) (hsk : s <= k) (h1 : 0 <= w1) (h0 : 0 <= w0) :
    0 <= dpStep s k w1 w0 := by
  unfold dpStep
  have hm : 0 <= k - s + 1 := Int.add_nonneg (Int.sub_nonneg.mpr hsk) (by decide : (0 : Int) <= 1)
  exact Int.add_nonneg (Int.mul_nonneg hs h1) (Int.mul_nonneg hm h0)

theorem hall_condition_slack {wGe wLe : Int} (h : wGe <= wLe) : 0 <= wLe - wGe :=
  Int.sub_nonneg.mpr h

theorem valuation_inj_slack {va vb : Int} (h : va <= vb) : 0 <= vb - va :=
  Int.sub_nonneg.mpr h

theorem minor_valuation_monotone {e1 e2 : Int} (h : e1 <= e2) : e1 + 1 <= e2 + 1 :=
  Int.add_le_add_right h 1

theorem missing_set_compl_add (s k : Int) : s + (k - s) = k := by
  have hs : k - s = k + -s := Int.sub_eq_add_neg
  rw [hs, Int.add_comm k (-s), ← Int.add_assoc s (-s) k, Int.add_right_neg, Int.zero_add]

end IntegralDiagonalTensors
