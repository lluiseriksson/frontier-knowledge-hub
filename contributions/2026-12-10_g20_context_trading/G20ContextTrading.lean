namespace G20ContextTrading

theorem bilateral_export_import_balance (e1 e2 e3 i1 i2 i3 : Int)
    (h1 : e1 = i2) (h2 : e2 = i3) (h3 : e3 = i1) :
    e1 + e2 + e3 = i1 + i2 + i3 := by
  rw [h1, h2, h3]
  ac_rfl

theorem supply_total_partition (b1 b2 b3 : Int) :
    b1 + (b2 + b3) = (b1 + b2) + b3 :=
  (Int.add_assoc b1 b2 b3).symm

theorem walras_revenue_conservation (p1 b1 p2 b2 : Int) :
    p1 * b1 + p2 * b2 = p2 * b2 + p1 * b1 :=
  Int.add_comm (p1 * b1) (p2 * b2)

theorem budget_clearing_fraction_cleared (c d denom rhs : Int)
    (h : c * d = rhs * denom) :
    c * d - rhs * denom = 0 := by
  rw [h, Int.sub_self]

theorem equilibrium_slack_nonneg (lhs psi : Int) (h : lhs <= psi) :
    0 <= psi - lhs :=
  Int.sub_nonneg_of_le h

theorem uniform_price_sum_identity (c1 c2 c3 : Int) :
    1 * c1 + 1 * c2 + 1 * c3 = c1 + c2 + c3 := by
  rw [Int.one_mul, Int.one_mul, Int.one_mul]

theorem clearing_weighted_sum_nonneg (p1 x1 p2 x2 : Int)
    (hp1 : 0 <= p1) (hx1 : 0 <= x1) (hp2 : 0 <= p2) (hx2 : 0 <= x2) :
    0 <= p1 * x1 + p2 * x2 :=
  Int.add_nonneg (Int.mul_nonneg hp1 hx1) (Int.mul_nonneg hp2 hx2)

theorem zero_sum_net_trade_balance (t1 t2 t3 : Int) (h : t1 + t2 + t3 = 0) :
    t1 + t2 = -t3 := by
  have hsub : (t1 + t2) - (-t3) = 0 := by
    rw [Int.sub_eq_add_neg, Int.neg_neg]
    exact h
  exact Int.sub_eq_zero.mp hsub

theorem tariff_wedge_nonneg (p_dom p_ext : Int) (h : p_ext <= p_dom) :
    0 <= p_dom - p_ext :=
  Int.sub_nonneg_of_le h

theorem context_allocation_homogeneity (t p b : Int) :
    (t * p) * b = t * (p * b) :=
  Int.mul_assoc t p b

theorem positive_denominator_pos (c p : Int) (hc : 0 < c) (hp : 0 < p) :
    0 < c * p :=
  Int.mul_pos hc hp

theorem bilateral_trade_symm_gap (e i : Int) (h : e = i) :
    e - i = 0 := by
  rw [h, Int.sub_self]

theorem g20_member_count : (20 : Nat) = 19 + 1 := rfl

theorem aggregate_deficit_surplus_split (surplus deficit net : Int)
    (h : net = surplus - deficit) :
    net + deficit = surplus := by
  rw [h, Int.sub_add_cancel]

theorem agent_demand_monotone (d1 d2 c : Int) (hd : d1 <= d2) (hc : 0 <= c) :
    c * d1 <= c * d2 :=
  Int.mul_le_mul_of_nonneg_left hd hc

theorem budget_nonneg_from_endowment (p1 b1 p2 b2 : Int)
    (hp1 : 0 <= p1) (hb1 : 0 <= b1) (hp2 : 0 <= p2) (hb2 : 0 <= b2) :
    0 <= p1 * b1 + p2 * b2 :=
  Int.add_nonneg (Int.mul_nonneg hp1 hb1) (Int.mul_nonneg hp2 hb2)

theorem multi_good_walras_diff (l1 r1 l2 r2 : Int)
    (h1 : l1 <= r1) (h2 : l2 <= r2) :
    l1 + l2 <= r1 + r2 :=
  Int.add_le_add h1 h2

theorem net_barter_invariant (x y delta : Int) :
    (x + delta) + (y - delta) = x + y := by
  simp only [Int.sub_eq_add_neg]
  have g : x + delta + (y + -delta) = x + y + (delta + -delta) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem weighted_excess_zero_at_clearing (p ex1 ex2 : Int)
    (h : p * ex1 + p * ex2 = 0) :
    p * (ex1 + ex2) = 0 := by
  rw [Int.mul_add]
  exact h

theorem supply_ceiling_trans (lhs mid psi : Int) (h1 : lhs <= mid) (h2 : mid <= psi) :
    lhs <= psi :=
  Int.le_trans h1 h2

end G20ContextTrading
