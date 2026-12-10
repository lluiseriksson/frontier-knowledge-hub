namespace BippaBregmanTransport

theorem proximal_descent_strict_objective (cx_next cx_prev rho d_breg : Int)
    (h1 : cx_next + rho * d_breg <= cx_prev)
    (hr : 0 < rho) (hd : 0 < d_breg) :
    cx_next < cx_prev := by
  have hpos : 0 < rho * d_breg := Int.mul_pos hr hd
  have hlt : cx_next < cx_next + rho * d_breg := Int.lt_add_of_pos_right cx_next hpos
  exact Int.lt_of_lt_of_le hlt h1

theorem symmetric_bregman_monotone (x y gx gy : Int)
    (hm : (x <= y ∧ gx <= gy) ∨ (y <= x ∧ gy <= gx)) :
    0 <= (gx - gy) * (x - y) := by
  match hm with
  | Or.inl h =>
    have h1 := Int.sub_nonpos_of_le h.2
    have h2 := Int.sub_nonpos_of_le h.1
    have hn1 := Int.neg_nonneg_of_nonpos h1
    have hn2 := Int.neg_nonneg_of_nonpos h2
    have hm1 := Int.mul_nonneg hn1 hn2
    rw [Int.neg_mul_neg] at hm1
    exact hm1
  | Or.inr h =>
    have h1 := Int.sub_nonneg_of_le h.2
    have h2 := Int.sub_nonneg_of_le h.1
    exact Int.mul_nonneg h1 h2

theorem slater_slack_strictly_pos (a ci s : Int)
    (hs : a + s = ci) (hlt : a < ci) :
    0 < s := by
  rw [← hs] at hlt
  have hsub := Int.sub_pos_of_lt hlt
  rw [Int.add_comm a s, Int.add_sub_cancel] at hsub
  exact hsub

theorem bounded_entropy_box_pos (x u : Int) (hx : 0 < x) (hu : x < u) :
    0 < x ∧ 0 < u - x :=
  And.intro hx (Int.sub_pos_of_lt hu)

theorem marginal_balance_rows (p00 p01 p10 p11 a0 a1 : Int)
    (h0 : p00 + p01 = a0) (h1 : p10 + p11 = a1) :
    (p00 + p01) + (p10 + p11) = a0 + a1 := by
  rw [h0, h1]

theorem reduced_cost_fixing_zero (c x : Int) (hc : 0 <= c) (hx : 0 <= x) :
    0 <= c * x :=
  Int.mul_nonneg hc hx

theorem bregman_self_zero (phi grad : Int) :
    phi - phi - grad * (0) = 0 := by
  rw [Int.sub_self, Int.mul_zero, Int.sub_zero]

theorem kkt_residual_nonneg (r : Int) :
    0 <= r * r := by
  match Int.le_total 0 r with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem slater_interior_gap (lo hi : Int) (h : lo < hi) :
    0 < hi - lo :=
  Int.sub_pos_of_lt h

theorem active_set_cardinality_le (a n : Nat) (h : a <= n) :
    0 <= n - a := by
  have _h := h
  exact Nat.zero_le (n - a)

theorem transport_total_mass_comm (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem block_coordinate_step_inc (k : Nat) :
    k < k + 1 :=
  Nat.lt_succ_self k

theorem newton_cg_iter_pos (m : Nat) :
    0 < m + 1 :=
  Nat.succ_pos m

theorem primal_dual_gap_cancel (p d : Int) (h : p = d) :
    p - d = 0 := by
  rw [h, Int.sub_self]

theorem box_slack_shift (x u : Int) :
    x + (u - x) = u := by
  rw [Int.sub_eq_add_neg, Int.add_comm u (-x)]
  have har : x + (-x + u) = (x + -x) + u := (Int.add_assoc x (-x) u).symm
  have zx : x + -x = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [har, zx, Int.zero_add]

theorem matrix_var_count_pos (m n : Nat) (hm : 0 < m) (hn : 0 < n) :
    0 < m * n :=
  Nat.mul_pos hm hn

theorem superlinear_residual_monotone (r1 r2 : Nat) (h : r1 <= r2) :
    r1 <= r2 + 1 :=
  Nat.le_trans h (Nat.le_succ r2)

theorem penalty_rho_pos_scale (r : Int) (hr : 0 < r) :
    0 < r * 1 := by
  rw [Int.mul_one]
  exact hr

theorem objective_sum_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem inequality_constraint_slack_sum (a s ci : Int) (h : a + s = ci) :
    ci - s = a := by
  rw [← h, Int.add_sub_cancel]

end BippaBregmanTransport
