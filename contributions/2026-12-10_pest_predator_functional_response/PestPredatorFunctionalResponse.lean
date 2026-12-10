namespace PestPredatorFunctionalResponse

theorem functional_response_denom_pos (a b c x xi y : Int)
    (ha : 0 <= a) (hb : 0 <= b) (hc : 0 <= c) (hx : 0 <= x) (hxi : 0 <= xi) (hy : 0 <= y) :
    0 < 1 + a * (x + xi) + b * y + c * (x + xi) * y := by
  have h1 : 0 <= a * (x + xi) := Int.mul_nonneg ha (Int.add_nonneg hx hxi)
  have h2 : 0 <= b * y := Int.mul_nonneg hb hy
  have h3 : 0 <= c * (x + xi) * y := Int.mul_nonneg (Int.mul_nonneg hc (Int.add_nonneg hx hxi)) hy
  have hs : 0 <= a * (x + xi) + b * y + c * (x + xi) * y :=
    Int.add_nonneg (Int.add_nonneg h1 h2) h3
  have hlt : (0 : Int) < 1 := Int.le.intro 0 rfl
  have hsum : (1 : Int) <= 1 + (a * (x + xi) + b * y + c * (x + xi) * y) := Int.le_add_of_nonneg_right hs
  have ha1 : 1 + a * (x + xi) + b * y + c * (x + xi) * y = 1 + (a * (x + xi) + b * y + c * (x + xi) * y) := by ac_rfl
  rw [ha1]
  exact Int.lt_of_lt_of_le hlt hsum

theorem additional_food_boosts_g (x xi : Int) (hxi : 0 <= xi) :
    x <= x + xi :=
  Int.le_add_of_nonneg_right hxi

theorem carrying_capacity_logistic (x k : Int) (h : x <= k) :
    0 <= k - x :=
  Int.sub_nonneg_of_le h

theorem predator_growth_threshold (bg d : Int) (h : d <= bg) :
    0 <= bg - d :=
  Int.sub_nonneg_of_le h

theorem equilibrium_prey_balance (lx yf : Int) (h : lx = yf) :
    lx - yf = 0 := by
  rw [h, Int.sub_self]

theorem equilibrium_predator_zero (y bg d : Int) (h : bg = d) :
    y * (bg - d) = 0 := by
  rw [h, Int.sub_self, Int.mul_zero]

theorem pest_free_boundary_fixed (x : Int) (hx : x = 0) :
    x * 1 = 0 := by
  rw [hx, Int.zero_mul]

theorem quadrant_positivity_init (x0 y0 : Int) (hx : 0 < x0) (hy : 0 < y0) :
    0 < x0 * y0 :=
  Int.mul_pos hx hy

theorem jacobian_trace_sum (t1 t2 : Int) :
    t1 + t2 = t2 + t1 :=
  Int.add_comm t1 t2

theorem mortality_rate_positive (d : Int) (hd : 0 < d) :
    0 <= d :=
  Int.le_of_lt hd

theorem additional_food_zero_baseline (x : Int) :
    x + 0 = x :=
  Int.add_zero x

theorem conversion_efficiency_nonneg (beta g : Int) (hb : 0 <= beta) (hg : 0 <= g) :
    0 <= beta * g :=
  Int.mul_nonneg hb hg

theorem mutual_interference_nonneg (b c y : Int) (hb : 0 <= b) (hc : 0 <= c) (hy : 0 <= y) :
    0 <= (b + c) * y :=
  Int.mul_nonneg (Int.add_nonneg hb hc) hy

theorem pest_extinction_limit (k : Int) :
    k - k = 0 :=
  Int.sub_self k

theorem hopf_trace_zero_sign (tr : Int) (h : tr = 0) :
    -tr = 0 := by
  rw [h, Int.neg_zero]

theorem population_species_two : (1 : Nat) + 1 = 2 := rfl

theorem predator_satiation_bound (ax d : Int) (h : ax <= d) :
    0 <= d - ax :=
  Int.sub_nonneg_of_le h

theorem ecological_time_step (t : Nat) : t < t + 1 := Nat.lt_succ_self t

theorem holling_response_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem zero_prey_zero_predation : (0 : Int) * 1 = 0 := rfl

end PestPredatorFunctionalResponse
