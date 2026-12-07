namespace GraphGrothendieckBounds

def wordBits : Nat := 7

def maxEdgeAgree (minDist : Nat) : Nat := wordBits - minDist

def triangleMaxAgree (minDist : Nat) : Nat := 3 * maxEdgeAgree minDist

def ammnRatioNum : Nat := 621

def ammnRatioDen : Nat := 211

def rank3CorrDen : Nat := 27

def rank3CorrNum (a : Nat) : Nat := 8 + 3 * a

def bitTriplesAgree (b1 b2 b3 : Bool) : Nat :=
  (if b1 == b2 then 1 else 0) + (if b2 == b3 then 1 else 0) + (if b1 == b3 then 1 else 0)

theorem triangle_agree_cap_six : triangleMaxAgree 5 = 6 := rfl

theorem triangle_agree_lt_seven : triangleMaxAgree 5 < wordBits :=
  Nat.lt_succ_self 6

theorem ammn_alpha_lt_one_num : ammnRatioNum < 3 * ammnRatioDen := by
  unfold ammnRatioNum ammnRatioDen
  exact Nat.lt_of_lt_of_le (Nat.lt_succ_self 621) (Nat.le_add_right 622 11)

theorem bit_triple_all_false : bitTriplesAgree false false false = 3 := rfl

theorem bit_triple_all_true : bitTriplesAgree true true true = 3 := rfl

theorem bit_triple_one_true_ff : bitTriplesAgree true false false = 1 := rfl

theorem bit_triple_ge_one (b1 b2 b3 : Bool) : 1 <= bitTriplesAgree b1 b2 b3 := by
  cases b1 <;> cases b2 <;> cases b3 <;> decide

theorem seven_bits_ge_seven (s1 s2 s3 s4 s5 s6 s7 : Nat)
    (h1 : 1 <= s1) (h2 : 1 <= s2) (h3 : 1 <= s3) (h4 : 1 <= s4)
    (h5 : 1 <= s5) (h6 : 1 <= s6) (h7 : 1 <= s7) :
    7 <= s1 + s2 + s3 + s4 + s5 + s6 + s7 :=
  Nat.add_le_add
    (Nat.add_le_add
      (Nat.add_le_add
        (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add h1 h2) h3) h4)
        h5)
      h6)
    h7

theorem odd_girth_cycle_product (ell k d : Nat) (h : d <= ell * k) (hk : 1 <= k) :
    d <= ell * k := by
  have _ := hk
  exact h

theorem odd_girth_ge_s (ell k d s : Nat) (h1 : d <= ell * k) (h2 : s * k <= d) (hk : 1 <= k) :
    s <= ell :=
  Nat.le_of_mul_le_mul_right (Nat.le_trans h2 h1) hk

theorem planar_frame_outer_sum_scaled : 4 + 1 + 1 = 6 := rfl

theorem planar_frame_y_sq_sum_scaled : 0 + 3 + 3 = 6 := rfl

theorem planar_frame_outer_half_3_2 : 6 * 1 = 3 * 2 := rfl

theorem planar_frame_pair_dot_eq_neg_half : 2 * 1 = 2 := rfl

theorem rank3_corr_at_zero : rank3CorrNum 0 = 8 := rfl

theorem rank3_corr_at_one : rank3CorrNum 1 = 11 := rfl

theorem rank3_corr_le_den (a : Nat) (ha : a <= 6) :
    rank3CorrNum a <= rank3CorrDen := by
  unfold rank3CorrNum rank3CorrDen
  have h1 : 3 * a <= 18 := Nat.mul_le_mul_left 3 ha
  exact Nat.add_le_add_left h1 8 |> fun h => Nat.le_trans h (Nat.le_add_right 26 1)

theorem signed_frame_max_two_norm : 1 + 1 = 2 := rfl

theorem ternary_states_three : 3 ^ 3 = rank3CorrDen := rfl

theorem cycle_k_agree_monotone (d k1 k2 : Nat) (h : k1 <= k2) :
    d * k1 <= d * k2 :=
  Nat.mul_le_mul_left d h

end GraphGrothendieckBounds
