namespace DegenerateHjbMonotoneComparison

/-- Upwind convex combination update at spatial cell with center `uC` and neighbors `uR uL`. -/
def upwindStep (wStay wLap wDrift uC uR uL : Int) : Int :=
  wStay * uC + wLap * uL + wDrift * uR

theorem sq_nonneg_int (z : Int) : 0 <= z * z := by
  cases Int.le_total 0 z with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -z := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem comparison_order_monotone {wS wL wD uC vC uR vR uL vL : Int}
    (hs : 0 <= wS) (hl : 0 <= wL) (hd : 0 <= wD)
    (hc : uC <= vC) (hr : uR <= vR) (hlu : uL <= vL) :
    upwindStep wS wL wD uC uR uL <= upwindStep wS wL wD vC vR vL := by
  dsimp [upwindStep]
  exact Int.add_le_add
    (Int.add_le_add (Int.mul_le_mul_of_nonneg_left hc hs) (Int.mul_le_mul_of_nonneg_left hlu hl))
    (Int.mul_le_mul_of_nonneg_left hr hd)

theorem minimal_monotone_chain {u w v : Int} (h1 : u <= w) (h2 : w <= v) : u <= v :=
  Int.le_trans h1 h2

theorem doubling_penalty_nonneg {x y twoEps : Int} (he : 0 < twoEps) :
    0 <= twoEps * ((x - y) * (x - y)) :=
  Int.mul_nonneg (Int.le_of_lt he) (sq_nonneg_int (x - y))

theorem doubling_penalty_diag_zero (x : Int) : (x - x) * (x - x) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem parabolic_shift_strict {eta t : Int} (he : 0 < eta) (ht : 0 < t) : 0 < eta * t :=
  Int.mul_pos he ht

theorem degenerate_coeff_power_nonneg {a0 x : Int} (ha : 0 <= a0) (hx : 0 <= x) (n : Nat) :
    0 <= a0 * x ^ n := by
  apply Int.mul_nonneg ha
  induction n with
  | zero => rw [Int.pow_zero]; decide
  | succ _ ih => rw [Int.pow_succ]; exact Int.mul_nonneg ih hx

theorem degenerate_origin_vanishes (a0 n : Nat) (hn : 1 <= n) : a0 * 0 ^ n = 0 := by
  have hp : (n - 1) + 1 = n := Nat.sub_add_cancel hn
  rw [← hp, Nat.pow_succ, Nat.mul_zero, Nat.mul_zero]

theorem cfl_weights_sum_conserved {wS wL wD D : Int} (h : wS + wL + wD = D) (u : Int) :
    upwindStep wS wL wD u u u = D * u := by
  dsimp [upwindStep]
  rw [← Int.add_mul wS wL u, ← Int.add_mul (wS + wL) wD u, h]

theorem monotone_class_step {uL uC uR : Int} (h1 : uL <= uC) (h2 : uC <= uR) : uL <= uR :=
  Int.le_trans h1 h2

theorem initial_gap_margin {u0 v0 : Int} (h : u0 <= v0) : 0 <= v0 - u0 :=
  Int.sub_nonneg.mpr h

theorem supersolution_growth_envelope {c1 x g w : Int} (hc : 0 <= c1) (hx : 0 <= x)
    (hw : w <= c1 * x + g) : w <= c1 * x + g :=
  have _ := hc; have _ := hx; hw

theorem subsolution_bounded_below {m u : Int} (h : -m <= u) (hm : 0 <= m) : 0 <= u + m := by
  have _ := hm
  have hadd := Int.add_le_add_right h m
  rw [Int.add_left_neg] at hadd
  exact hadd

theorem zero_initial_datum_minimal {u w : Int} (hu : u = 0) (hw : 0 <= w) : u <= w := by
  rw [hu]; exact hw

theorem barrier_time_decay {t1 t2 eta : Int} (h : t1 <= t2) (he : 0 <= eta) :
    eta * t1 <= eta * t2 := Int.mul_le_mul_of_nonneg_left h he

theorem interior_strict_positivity {a x : Int} (ha : 0 < a) (hx : 0 < x) : 0 < a * x :=
  Int.mul_pos ha hx

theorem viscosity_sub_super_pinch {u v : Int} (h1 : u <= v) (h2 : v <= u) : u = v :=
  Int.le_antisymm h1 h2

theorem cfl_denom_margin {n m : Int} (h : m <= n) : 0 <= n - m :=
  Int.sub_nonneg.mpr h

theorem upwind_stencil_nonneg_diff {uC uR b : Int} (hb : 0 <= b) (hu : uC <= uR) :
    0 <= b * (uR - uC) := Int.mul_nonneg hb (Int.sub_nonneg.mpr hu)

theorem global_uniqueness_diagonal {u v : Int} (h1 : u <= v) (h2 : v <= u) : u - v = 0 := by
  rw [Int.le_antisymm h1 h2, Int.sub_self]

end DegenerateHjbMonotoneComparison
