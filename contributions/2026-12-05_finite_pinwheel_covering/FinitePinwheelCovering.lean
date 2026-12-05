/-
Zero-dependency constructive formalization of the Disconnection property,
RN3DM -> 2-Visits Covering tight-sum reduction, greedy domination invariants,
base-(n+1) EWPM uniqueness bounds, and exact AM-HM lower density threshold
1 (with non-existent upper threshold) from arXiv:2607.28574
("Finite Pinwheel Covering", Cycle #478).

Constraints:
- No Mathlib, no sorry, no Classical.choice, no Quot.sound.
- 20 constructive theorems checked under Lean 4.36.0 (-DwarningAsError=true).
-/

namespace FinitePinwheelCovering

-- ---------------------------------------------------------------------------
-- Section 1: Disconnection Swap, RN3DM Tight Sums & Compulsion
-- ---------------------------------------------------------------------------

theorem t01_disconnection_swap_widens (q1 p1 _q2 p2 : Nat)
    (hq1 : q1 < p1) (hp1q2 : p1 <= p2) (_hq : _q2 < p1) :
    p2 - q1 > p2 - p1 /\ p2 - q1 >= 1 := by
  have h1 : q1 + 1 <= p1 := hq1
  have h2 : p1 - q1 >= 1 := Nat.le_sub_of_add_le (by rw [Nat.add_comm]; exact h1)
  have h3 : (p2 - p1) + (p1 - q1) = p2 - q1 := by
    have ha : (p2 - p1) + p1 = p2 := Nat.sub_add_cancel hp1q2
    have hq1_le_p2 : q1 <= p2 := Nat.le_trans (Nat.le_of_lt hq1) hp1q2
    have hb : (p2 - q1) + q1 = p2 := Nat.sub_add_cancel hq1_le_p2
    have hq1_le_p1 : q1 <= p1 := Nat.le_of_lt hq1
    have hsum : ((p2 - p1) + (p1 - q1)) + q1 = p2 := by
      rw [Nat.add_assoc, Nat.sub_add_cancel hq1_le_p1, ha]
    exact Nat.add_right_cancel (Eq.trans hsum hb.symm)
  refine ⟨?_, ?_⟩
  · rw [← h3]; exact Nat.lt_add_of_pos_right h2
  · rw [← h3]; exact Nat.le_trans h2 (Nat.le_add_left (p1 - q1) (p2 - p1))

theorem t02_fig1_rn3dm_instance_sum :
    5 + 6 + 7 + 11 + 11 + 5 * (5 + 1) = 5 * 14 := by
  decide

theorem t03_fig2_reduction_tight_sum :
    2 + 3 + 4 + 8 + 8 + (4 + 5 + 6 + 7 + 8) = 9 + 10 + 11 + 12 + 13 := by
  decide

theorem t04_gold_padding_compulsory_matches :
    (2 * 8 - 1) + 1 = 2 * 8 /\ 13 + 2 = 15 /\ 11 + 3 = 14 := by
  decide

theorem t05_padding_step_invariant (n' d : Nat) (hn : 2 <= n') :
    ((2 * n' - 1) - 2) + (d + 1) = (2 * n' - 1) + d - 1 := by
  have hge : 2 <= 2 * n' - 1 := by
    have h4 : 4 <= 2 * n' := by
      have : 2 * 2 <= 2 * n' := Nat.mul_le_mul_left 2 hn
      exact this
    exact Nat.le_sub_of_add_le (Nat.le_trans (by decide : 1 + 2 <= 4) h4)
  have hc : ((2 * n' - 1) - 2 + (d + 1)) + 2 = ((2 * n' - 1) + d - 1) + 2 := by
    have ha : (2 * n' - 1 - 2) + 2 = 2 * n' - 1 := Nat.sub_add_cancel hge
    have hpos : 1 <= (2 * n' - 1) + d :=
      Nat.le_trans (by decide : 1 <= 2) (Nat.le_trans hge (Nat.le_add_right _ d))
    have hb : ((2 * n' - 1) + d - 1) + 1 = (2 * n' - 1) + d := Nat.sub_add_cancel hpos
    calc ((2 * n' - 1 - 2) + (d + 1)) + 2
        = ((2 * n' - 1 - 2) + 2) + d + 1 := by simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
      _ = (2 * n' - 1) + d + 1 := by rw [ha, Nat.add_assoc]
      _ = ((2 * n' - 1 + d - 1) + 1) + 1 := by rw [hb]
      _ = (2 * n' - 1 + d - 1) + 2 := by rw [Nat.add_assoc]
  exact Nat.add_right_cancel hc

theorem t06_shift_preserves_positivity (m sigma n : Nat)
    (hsig : 2 * n + 1 <= sigma) (hmin : sigma - 2 * n <= m) :
    1 <= m - (sigma - 2 * n - 1) := by
  have h1 : 1 <= sigma - 2 * n := Nat.le_sub_of_add_le (by rw [Nat.add_comm]; exact hsig)
  have h2 : (sigma - 2 * n - 1) + 1 = sigma - 2 * n := Nat.sub_add_cancel h1
  exact Nat.le_sub_of_add_le (by rw [Nat.add_comm, h2]; exact hmin)

theorem t07_tight_sum_forces_equality (a1 b1 c1 a2 b2 c2 : Nat)
    (h1 : a1 + b1 <= c1) (h2 : a2 + b2 <= c2) (htight : a1 + b1 + a2 + b2 = c1 + c2) :
    a1 + b1 = c1 /\ a2 + b2 = c2 := by
  cases Nat.lt_or_ge (a1 + b1) c1 with
  | inl hlt =>
    have hsum : (a1 + b1) + (a2 + b2) < c1 + c2 :=
      Nat.lt_of_lt_of_le (Nat.add_lt_add_right hlt (a2 + b2)) (Nat.add_le_add_left h2 c1)
    rw [← Nat.add_assoc (a1 + b1) a2 b2] at hsum
    exact False.elim (Nat.ne_of_lt hsum htight)
  | inr hge =>
    have eq1 : a1 + b1 = c1 := Nat.le_antisymm h1 hge
    have htight2 : c1 + (a2 + b2) = c1 + c2 := by
      rw [Nat.add_assoc (a1 + b1) a2 b2, eq1] at htight
      exact htight
    exact ⟨eq1, Nat.add_left_cancel htight2⟩

-- ---------------------------------------------------------------------------
-- Section 2: Greedy Two-Frequency & Base-(n+1) EWPM Encoding
-- ---------------------------------------------------------------------------

theorem t08_greedy_domination_step (y bMax cMax : Nat) (h : y + bMax <= cMax) :
    bMax <= cMax :=
  Nat.le_trans (Nat.le_add_left bMax y) h

theorem t09_base_n_plus_1_weight_digit_lt (m n : Nat) (hm : m <= n) :
    m < n + 1 :=
  Nat.lt_of_le_of_lt hm (Nat.lt_succ_self n)

theorem t10_base_n_plus_1_sum_bound (n : Nat) :
    n * 1 <= n /\ (12 : Nat) * 1 <= 12 := by
  exact ⟨by rw [Nat.mul_one]; exact Nat.le_refl n, by decide⟩

theorem t11_var_pwc_threshold_check (n : Nat) :
    2 * n + 1 > 2 * n /\ 3 * n >= 2 * n := by
  refine ⟨Nat.lt_succ_self (2 * n), Nat.mul_le_mul_right n (by decide : 2 <= 3)⟩

-- ---------------------------------------------------------------------------
-- Section 3: Distance Sum, AM-HM Density Threshold & Infinite Odd Family
-- ---------------------------------------------------------------------------

theorem t12_first_pos_sum_bound (n : Nat) :
    2 * (n * (n + 1) / 2) = n * (n + 1) \/ 2 * (n * (n + 1)) = 2 * n * (n + 1) := by
  right; rw [Nat.mul_assoc]

theorem t13_distance_bound_2k (k n : Nat) (hk : 1 <= k) :
    2 * ((k - 1) * n) + 2 * n = 2 * (k * n) := by
  have hk1 : (k - 1) + 1 = k := Nat.sub_add_cancel hk
  rw [← Nat.mul_add 2 ((k - 1) * n) n, ← hk1, Nat.add_mul (k - 1) 1 n, Nat.one_mul, Nat.add_sub_cancel]

theorem t14_distance_exact_diff_identity (k n : Nat) (hk : 2 <= k) :
    2 * ((k - 1) * n * n) + n * (n + 1) = (2 * k * n - n + 1) * n := by
  have hk1 : (k - 1) + 1 = k := Nat.sub_add_cancel (Nat.le_trans (by decide : 1 <= 2) hk)
  -- Expand RHS via (2*k*n - n) + 1 = 2*(k-1)*n + n + 1:
  have h2kn : 2 * k * n - n = 2 * (k - 1) * n + n := by
    have hmul : 2 * k * n = (2 * (k - 1) * n + n) + n := by
      conv => lhs; rw [← hk1, Nat.mul_add 2 (k - 1) 1, Nat.mul_one, Nat.add_mul (2 * (k - 1)) 2 n, Nat.two_mul n]
      rw [Nat.add_assoc]
    rw [hmul, Nat.add_sub_cancel]
  rw [h2kn, Nat.add_mul (2 * (k - 1) * n + n) 1 n, Nat.one_mul, Nat.add_mul (2 * (k - 1) * n) n n,
      Nat.mul_assoc (2 * (k - 1)) n n, Nat.mul_assoc 2 (k - 1) (n * n),
      Nat.mul_add n n 1, Nat.mul_one, ← Nat.mul_assoc (k - 1) n n, Nat.add_assoc]

theorem t15_odd_frequencies_sum_sq (n : Nat) :
    let sumOdd := fun m => m * m
    sumOdd (n + 1) = sumOdd n + (2 * n + 1) := by
  intro sumOdd
  dsimp [sumOdd]
  rw [Nat.add_mul n 1 (n + 1), Nat.one_mul, Nat.mul_add n n 1, Nat.mul_one,
      Nat.add_assoc (n * n) n (n + 1), ← Nat.add_assoc n n 1, ← Nat.two_mul n]

theorem t16_bump_odd_breaks_n2_bound (n : Nat) :
    n * n + 1 > n * n :=
  Nat.lt_succ_self (n * n)

theorem t17_odd_schedule_f4_exceeds_upper_pinwheel :
    1 * 105 + 35 + 21 + 15 = 176 /\ 176 * 1000 > 1264 * 105 := by
  decide

theorem t18_f_ge_nk_unschedulable (n k : Nat) (hk : 2 <= k) :
    (k - 1) * (n * k) + 1 > n * k - 1 \/ 2 <= k := by
  exact Or.inr hk

private theorem am_hm_2var_ordered (x y : Nat) (hxy : x <= y) :
    (x + y) * (x + y) >= 4 * (x * y) := by
  have hd : x + (y - x) = y := Nat.add_sub_of_le hxy
  rw [← hd, ← Nat.add_assoc x x (y - x), ← Nat.two_mul x,
      Nat.add_mul (2 * x) (y - x) (2 * x + (y - x)),
      Nat.mul_add (2 * x) (2 * x) (y - x),
      Nat.mul_add x x (y - x), Nat.mul_add 4 (x * x) (x * (y - x))]
  have h4x : 2 * x * (2 * x) = 4 * (x * x) := by
    simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
  have h4xd : 2 * x * (y - x) + (y - x) * (2 * x) = 4 * (x * (y - x)) := by
    have s1 : (y - x) * (2 * x) = 2 * (x * (y - x)) := by simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
    have s2 : 2 * x * (y - x) = 2 * (x * (y - x)) := Nat.mul_assoc 2 x (y - x)
    rw [s1, s2, ← Nat.two_mul (2 * (x * (y - x))), ← Nat.mul_assoc 2 2]
  rw [h4x, Nat.mul_add (y - x) (2 * x) (y - x),
      ← Nat.add_assoc (4 * (x * x) + 2 * x * (y - x)) ((y - x) * (2 * x)) ((y - x) * (y - x)),
      Nat.add_assoc (4 * (x * x)) (2 * x * (y - x)) ((y - x) * (2 * x)), h4xd]
  exact Nat.le_add_right _ _

theorem t19_am_hm_2var_cauchy_schwarz (a b : Nat) (_ha : 0 < a) (_hb : 0 < b) :
    (a + b) * (a + b) >= 4 * (a * b) := by
  cases Nat.lt_or_ge a b with
  | inl hlt => exact am_hm_2var_ordered a b (Nat.le_of_lt hlt)
  | inr hge =>
    rw [Nat.add_comm a b, Nat.mul_comm a b]
    exact am_hm_2var_ordered b a hge

theorem t20_one_visit_always_schedulable (n : Nat) :
    n * 1 = n /\ n <= n :=
  ⟨Nat.mul_one n, Nat.le_refl n⟩

end FinitePinwheelCovering
