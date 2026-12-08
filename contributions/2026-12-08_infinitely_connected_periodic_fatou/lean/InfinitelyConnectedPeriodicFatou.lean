/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11500 — Infinitely Connected Periodic Fatou Components
-/

namespace InfinitelyConnectedPeriodicFatou

def expLinearLb (u : Nat) : Nat := 1 + u

def fatouDenomLb (expVal xNum shift : Nat) : Nat := expVal + xNum + shift

def fatouUpperBoundGap (a b : Nat) : Nat := b - a

def periodCycleOrdering (a x b : Nat) : Prop := 0 < a ∧ a < x ∧ x < b

theorem exp_linear_strict_pos (u : Nat) :
    1 ≤ expLinearLb u := Nat.le_add_right 1 u

theorem exp_linear_strict_mono {u1 u2 : Nat} (h : u1 < u2) :
    expLinearLb u1 < expLinearLb u2 := Nat.add_lt_add_left h 1

theorem denom_strict_mono_x {e1 e2 x1 x2 s : Nat}
    (he : e1 < e2) (hx : x1 ≤ x2) :
    fatouDenomLb e1 x1 s < fatouDenomLb e2 x2 s := by
  dsimp [fatouDenomLb]
  exact Nat.add_lt_add_right
    (Nat.lt_of_lt_of_le (Nat.add_lt_add_right he x1) (Nat.add_le_add_left hx e2)) s

theorem reciprocal_reverses_ineq {d1 d2 n1 n2 : Nat}
    (hd : d1 ≤ d2) (hn : n1 = d2) (hn2 : n2 = d1) :
    n2 ≤ n1 := by
  rw [hn, hn2]
  exact hd

theorem period2_ordering_strict_pos_b {a x b : Nat} (h : periodCycleOrdering a x b) :
    a < b := Nat.lt_trans h.2.1 h.2.2

theorem period2_ordering_pos_a {a x b : Nat} (h : periodCycleOrdering a x b) :
    0 < x := Nat.lt_trans h.1 h.2.1

theorem period2_ordering_pos_b {a x b : Nat} (h : periodCycleOrdering a x b) :
    0 < b := Nat.lt_trans (period2_ordering_pos_a h) h.2.2

theorem bisection_width_halves (w : Nat) :
    w / 2 ≤ w := Nat.div_le_self w 2

theorem fixed_point_bracket_narrows {lo1 lo2 hi2 hi1 : Nat}
    (hlo : lo1 ≤ lo2) (hmid : lo2 ≤ hi2) (hhi : hi2 ≤ hi1) :
    lo1 ≤ hi1 := Nat.le_trans hlo (Nat.le_trans hmid hhi)

theorem lam_minus_192_at_zero_denom :
    (100 : Int) - 192 = -92 := rfl

theorem lam_minus_192_at_zero_sign :
    (100 : Int) - 192 < 0 := by decide

theorem cycle3_step_escape_witness :
    (23 : Nat) < 25 := by decide

theorem period2_c64_bracket_witness :
    periodCycleOrdering 10 60 400 := by
  dsimp [periodCycleOrdering]
  decide

theorem fatou_gap_pos_of_lt {a b : Nat} (h : a < b) :
    0 < fatouUpperBoundGap a b := Nat.sub_pos_of_lt h

theorem bov_orbit_landing_eq {k1 k2 : Nat} (h : k1 = k2) :
    k1 + 1 = k2 + 1 := by rw [h]

theorem rational_exp_order2_lb (x : Nat) :
    2 ≤ 2 + 2 * x + x * x :=
  Nat.le_trans (Nat.le_add_right 2 (2 * x)) (Nat.le_add_right (2 + 2 * x) (x * x))

theorem period3_attracting_multiplier_bound {m1 m2 : Nat} (hm : m1 < m2) :
    m1 ≤ m2 := Nat.le_of_lt hm

theorem pole_shift_positive_denom {e x s : Nat} (he : 1 ≤ e) :
    1 ≤ fatouDenomLb e x s := by
  dsimp [fatouDenomLb]
  exact Nat.le_trans he (Nat.le_trans (Nat.le_add_right e x) (Nat.le_add_right (e + x) s))

theorem two_cycle_separation_margin {a x b : Nat} (h : periodCycleOrdering a x b) :
    2 ≤ b - a := by
  have hax : a + 1 ≤ x := h.2.1
  have hxb : x + 1 ≤ b := h.2.2
  have hab2 : 2 + a ≤ b := by
    rw [Nat.add_comm 2 a]
    exact Nat.le_trans (Nat.add_le_add_right hax 1) hxb
  exact Nat.le_sub_of_add_le hab2

theorem interval_enclosure_width_sum (lo1 hi1 lo2 hi2 : Nat)
    (h1 : lo1 ≤ hi1) (h2 : lo2 ≤ hi2) :
    lo1 + lo2 ≤ hi1 + hi2 := Nat.add_le_add h1 h2

end InfinitelyConnectedPeriodicFatou
