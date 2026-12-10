namespace LlmRoutingAuctions

theorem welfare_transfer_cancellation (val pay1 pay2 cost1 cost2 : Int) :
    (val - (pay1 + pay2)) + (pay1 - cost1) + (pay2 - cost2) =
      val - (cost1 + cost2) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have g : val + (-pay1 + -pay2) + (pay1 + -cost1) + (pay2 + -cost2) =
      val + (-cost1 + -cost2) + ((-pay1 + pay1) + (-pay2 + pay2)) := by ac_rfl
  rw [g, Int.add_left_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]

theorem single_crossing_monotone_shift (dh fh dl fl cl ch tl th : Int)
    (hc : cl <= ch) (ht : th <= tl)
    (hl : 0 <= (dh * fh - cl * th) - (dl * fl - cl * tl)) :
    0 <= (dh * fh - ch * th) - (dl * fl - ch * tl) := by
  have hid : ((dh * fh - ch * th) - (dl * fl - ch * tl)) -
      ((dh * fh - cl * th) - (dl * fl - cl * tl)) = (ch - cl) * (tl - th) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.neg_add]
    have g : dh * fh + -(ch * th) + (-(dl * fl) + ch * tl) +
        (-(dh * fh) + cl * th + (dl * fl + -(cl * tl))) =
        ch * tl + -(ch * th) + (-(cl * tl) + cl * th) +
        ((dh * fh + -(dh * fh)) + (-(dl * fl) + dl * fl)) := by ac_rfl
    rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]
    ac_rfl
  have hdiff : 0 <= (ch - cl) * (tl - th) :=
    Int.mul_nonneg (Int.sub_nonneg_of_le hc) (Int.sub_nonneg_of_le ht)
  rw [<- hid] at hdiff
  have hsum := Int.add_nonneg hdiff hl
  rw [Int.sub_add_cancel] at hsum
  exact hsum

theorem asymmetric_specialist_discount_pos (am ac bc bm : Int)
    (ha : ac < am) (hb : bm < bc) :
    0 < (am - ac) + (bc - bm) :=
  Int.add_pos (Int.sub_pos_of_lt ha) (Int.sub_pos_of_lt hb)

theorem separable_type_utility_add (p1 u1 p2 u2 : Int)
    (hp1 : 0 <= p1) (hu1 : 0 <= u1) (hp2 : 0 <= p2) (hu2 : 0 <= u2) :
    0 <= p1 * u1 + p2 * u2 :=
  Int.add_nonneg (Int.mul_nonneg hp1 hu1) (Int.mul_nonneg hp2 hu2)

theorem provider_fee_factorization (rho m t : Int) :
    (rho * m) * t = rho * (m * t) :=
  Int.mul_assoc rho m t

theorem routing_probability_simplex (p1 p2 : Int) (h : p1 + p2 = 1) :
    1 - p1 = p2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem marginal_cost_monotone_quote (q1 q2 : Int) (h : q1 <= q2) :
    0 <= q2 - q1 :=
  Int.sub_nonneg_of_le h

theorem customer_surplus_nonneg (r pay : Int) (h : pay <= r) :
    0 <= r - pay :=
  Int.sub_nonneg_of_le h

theorem provider_profit_nonneg (rev cost : Int) (h : cost <= rev) :
    0 <= rev - cost :=
  Int.sub_nonneg_of_le h

theorem discount_factor_unit_interval (d : Int) (hd0 : 0 <= d) (hd1 : d <= 1) :
    0 <= d * (1 - d) :=
  Int.mul_nonneg hd0 (Int.sub_nonneg_of_le hd1)

theorem query_type_count_pos (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

theorem provider_count_pos (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem cache_tuple_symm (d1 d2 : Int) :
    d1 + d2 = d2 + d1 :=
  Int.add_comm d1 d2

theorem interim_payoff_bound (u umax : Int) (h : u <= umax) :
    0 <= umax - u :=
  Int.sub_nonneg_of_le h

theorem mixed_equilibrium_weight_sum (w1 w2 : Int) (h : w1 + w2 = 1) :
    w1 + w2 - 1 = 0 := by
  rw [h, Int.sub_self]

theorem price_monotonicity_gap (c1 c2 p1 p2 : Int) (hc : c1 <= c2) (hp : p1 <= p2) :
    0 <= (c2 - c1) + (p2 - p1) :=
  Int.add_nonneg (Int.sub_nonneg_of_le hc) (Int.sub_nonneg_of_le hp)

theorem token_multiplier_pos (m t : Int) (hm : 0 < m) (ht : 0 < t) :
    0 < m * t :=
  Int.mul_pos hm ht

theorem efficiency_gap_nonneg (w_opt w_mon : Int) (h : w_mon <= w_opt) :
    0 <= w_opt - w_mon :=
  Int.sub_nonneg_of_le h

theorem private_cost_grid_size (l : Nat) (hl : 1 <= l) :
    0 < l :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hl

theorem auction_welfare_additive (cs ps : Int) :
    cs + ps = ps + cs :=
  Int.add_comm cs ps

end LlmRoutingAuctions
