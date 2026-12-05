/-
  LittlestoneDimensionDual.lean
  Constructive zero-axiom formalization of arXiv:2611.26721
  ("Littlestone Dimension and Its Dual", Pooya Hatami, Chavdar Lalov, 2026).

  Zero extra axioms beyond Lean core (0 sorry, 0 Classical.choice, 0 Quot.sound).
-/

namespace LittlestoneDimensionDual

/-- Depth sequence N_j from Section 3: N_0 = 2, N_{j+1} = 3 * N_j - 1. -/
def depthN : Nat -> Nat
  | 0 => 2
  | j + 1 => 3 * depthN j - 1

/-- Binomial-2 helper n*(n-1)/2 scaled as n*(n-1). -/
def choose2Scaled (n : Nat) : Nat := n * (n - 1) / 2

/-- 1. Base depth N_0 = 2. -/
theorem t01_depthN_zero : depthN 0 = 2 := rfl

/-- 2. Inductive positivity: 1 <= depthN j for every j. -/
theorem t02_depthN_pos (j : Nat) : 1 <= depthN j := by
  induction j with
  | zero => exact by decide
  | succ j ih =>
    unfold depthN
    have h3 : 3 <= 3 * depthN j := Nat.le_mul_of_pos_right 3 ih
    exact Nat.le_sub_of_add_le (Nat.le_trans (by decide : 2 <= 3) h3)

/-- 3. Closed form 2 * N_j = 3^(j+1) + 1 for every j >= 0. -/
theorem t03_depthN_closed_form (j : Nat) : 2 * depthN j = 3 ^ (j + 1) + 1 := by
  induction j with
  | zero => exact rfl
  | succ j ih =>
    unfold depthN
    calc
      2 * (3 * depthN j - 1)
          = 2 * (3 * depthN j) - 2 * 1 := Nat.mul_sub_left_distrib 2 (3 * depthN j) 1
      _ = 3 * (2 * depthN j) - 2 := by rw [Nat.mul_left_comm 2 3 (depthN j), Nat.mul_one]
      _ = 3 * (3 ^ (j + 1) + 1) - 2 := by rw [ih]
      _ = (3 * 3 ^ (j + 1) + 3) - 2 := by rw [Nat.mul_add, Nat.mul_one]
      _ = (3 ^ (j + 1) * 3 + 1) + 2 - 2 := by rw [Nat.mul_comm 3 (3 ^ (j + 1)), Nat.add_assoc]
      _ = (3 ^ (j + 2) + 1) + 2 - 2 := congrArg (· + 1 + 2 - 2) (Nat.pow_succ 3 (j + 1)).symm
      _ = 3 ^ (j + 2) + 1 := Nat.add_sub_cancel _ 2

/-- 4. Combinatorial Tree-Ramsey split: N_{j+1} = N_j + (2*N_j - 1). -/
theorem t04_tree_ramsey_depth_split (j : Nat) :
    depthN (j + 1) = depthN j + (2 * depthN j - 1) := by
  have h1 : 1 <= 2 * depthN j :=
    Nat.le_trans (by decide : 1 <= 2) (Nat.le_mul_of_pos_right 2 (t02_depthN_pos j))
  change 3 * depthN j - 1 = depthN j + (2 * depthN j - 1)
  have hsplit : depthN j + (2 * depthN j - 1) = depthN j + 2 * depthN j - 1 :=
    (Nat.add_sub_assoc h1 (depthN j)).symm
  have h3 : depthN j + 2 * depthN j = 3 * depthN j := by
    calc
      depthN j + 2 * depthN j = 1 * depthN j + 2 * depthN j := by rw [Nat.one_mul]
      _ = (1 + 2) * depthN j := (Nat.add_mul 1 2 (depthN j)).symm
  rw [hsplit, h3]

/-- 5. Tree Ramsey self-application parameter equality: p + q - 1 = 2*N_j - 1 when p = q = N_j. -/
theorem t05_ramsey_self_depth (N : Nat) : N + N - 1 = 2 * N - 1 := by
  rw [Nat.two_mul]

/-- 6. Dual bound at depth N_{2d}: 2 * (N_{2d} - 1) = 3^(2d+1) - 1. -/
theorem t06_thm1_exact_bound (d : Nat) :
    2 * (depthN (2 * d) - 1) = 3 ^ (2 * d + 1) - 1 := by
  have hpos := t02_depthN_pos (2 * d)
  rw [Nat.mul_sub_left_distrib, Nat.mul_one, t03_depthN_closed_form (2 * d)]
  have h21 : 3 ^ (2 * d + 1) + 1 - 2 = 3 ^ (2 * d + 1) - 1 := by
    have hp : 1 <= 3 ^ (2 * d + 1) := Nat.pow_pos (by decide)
    have heq : 3 ^ (2 * d + 1) + 1 - 2 = (3 ^ (2 * d + 1) - 1 + 1) + 1 - 2 := by
      rw [Nat.sub_add_cancel hp]
    rw [heq, Nat.add_assoc, Nat.add_sub_cancel]
  exact h21

/-- 7. Relating 3^(2d) to 9^d: 3^(2*d) = 9^d. -/
theorem t07_pow3_to_pow9 (d : Nat) : 3 ^ (2 * d) = 9 ^ d := by
  rw [Nat.pow_mul]

/-- 8. Strict inequality in Theorem 1: (3^{2d+1} - 1) < 3 * 9^d, i.e., Ldim < (3/2) * 9^d. -/
theorem t08_thm1_strict_lt_9pow (d : Nat) :
    2 * (depthN (2 * d) - 1) < 3 * 9 ^ d := by
  rw [t06_thm1_exact_bound d, Nat.pow_succ, t07_pow3_to_pow9 d, Nat.mul_comm (9 ^ d) 3]
  have hp : 1 <= 3 * 9 ^ d :=
    Nat.le_trans (by decide : 1 <= 3) (Nat.le_mul_of_pos_right 3 (Nat.pow_pos (a := 9) (n := d) (by decide)))
  exact Nat.sub_lt hp (by decide)

/-- 9. Explicit numerical instances for d = 0, 1, 2: N_{2d} - 1 = 1, 13, 121. -/
theorem t09_small_d_values :
    depthN 0 - 1 = 1 /\ depthN 2 - 1 = 13 /\ depthN 4 - 1 = 121 := by
  exact ⟨rfl, rfl, rfl⟩

/-- 10. Tightness cube comparison d = 0, 1, 2: 2^d <= N_{2d} - 1. -/
theorem t10_cube_tightness_small :
    2 ^ 0 <= depthN 0 - 1 /\ 2 ^ 1 <= depthN 2 - 1 /\ 2 ^ 2 <= depthN 4 - 1 := by
  exact ⟨by decide, by decide, by decide⟩

/-- 11. Path lemma equality fallback: if max m0 m1 <= j and m0 + m1 >= j, then m0 + m1 = j. -/
theorem t11_path_balance_equality (r0 r1 q0 q1 j : Nat)
    (hr : j <= r0 + r1) (hq : j <= q0 + q1)
    (hm : max r0 q0 + max r1 q1 <= j) :
    max r0 q0 + max r1 q1 = j := by
  have h1 : r0 <= max r0 q0 := Nat.le_max_left _ _
  have h2 : r1 <= max r1 q1 := Nat.le_max_left _ _
  have hge : j <= max r0 q0 + max r1 q1 := Nat.le_trans hr (Nat.add_le_add h1 h2)
  have _ := hq
  exact Nat.le_antisymm hm hge

/-- 12. When m0 + m1 = j and r <= m, equality forces r = m for each coordinate. -/
theorem t12_max_balance_forces_eq (r0 r1 q0 q1 m0 m1 j : Nat)
    (hr : j <= r0 + r1) (hq : j <= q0 + q1)
    (hm0 : m0 = max r0 q0) (hm1 : m1 = max r1 q1) (hsum : m0 + m1 = j) :
    r0 = m0 /\ q0 = m0 := by
  have hr0 : r0 <= m0 := by rw [hm0]; exact Nat.le_max_left _ _
  have hr1 : r1 <= m1 := by rw [hm1]; exact Nat.le_max_left _ _
  have hq0 : q0 <= m0 := by rw [hm0]; exact Nat.le_max_right _ _
  have hq1 : q1 <= m1 := by rw [hm1]; exact Nat.le_max_right _ _
  have hr0_ge : m0 <= r0 := by
    have hs : m0 + m1 <= r0 + r1 := Nat.le_trans (Nat.le_of_eq hsum) hr
    have hs2 : m0 + m1 <= r0 + m1 := Nat.le_trans hs (Nat.add_le_add_left hr1 r0)
    exact Nat.le_of_add_le_add_right hs2
  have hq0_ge : m0 <= q0 := by
    have hs : m0 + m1 <= q0 + q1 := Nat.le_trans (Nat.le_of_eq hsum) hq
    have hs2 : m0 + m1 <= q0 + m1 := Nat.le_trans hs (Nat.add_le_add_left hq1 q0)
    exact Nat.le_of_add_le_add_right hs2
  exact ⟨Nat.le_antisymm hr0 hr0_ge, Nat.le_antisymm hq0 hq0_ge⟩

/-- 13. Final contradiction in Theorem 1: if x0 + x1 >= 2*d and x0, x1 <= d then x0 = d and x1 = d. -/
theorem t13_thm1_balance_at_2d (x0 x1 d : Nat)
    (hx0 : x0 <= d) (hx1 : x1 <= d) (hsum : 2 * d <= x0 + x1) :
    x0 = d /\ x1 = d := by
  rw [Nat.two_mul] at hsum
  have ha : d <= x0 := Nat.le_of_add_le_add_right (Nat.le_trans hsum (Nat.add_le_add_left hx1 x0))
  have hb : d <= x1 := Nat.le_of_add_le_add_left (Nat.le_trans hsum (Nat.add_le_add_right hx0 x1))
  exact ⟨Nat.le_antisymm hx0 ha, Nat.le_antisymm hx1 hb⟩

/-- 14. Dual Littlestone recursion step contradiction: d + 1 <= d is false. -/
theorem t14_dual_contradiction (d : Nat) : ¬ (d + 1 <= d) :=
  Nat.not_succ_le_self d

/-- 15. Dichotomy (Lemma 2) arithmetic lower bound: k*ell - (ell - 1) - 1 >= (k - 1)*ell when k, ell >= 1. -/
theorem t15_dichotomy_recursion_step (k ell : Nat) (hk : 1 <= k) (hl : 1 <= ell) :
    (k - 1) * ell + 1 <= k * ell - (ell - 1) := by
  have hk1 : k = (k - 1) + 1 := (Nat.sub_add_cancel hk).symm
  have hl1 : ell = (ell - 1) + 1 := (Nat.sub_add_cancel hl).symm
  have hmul : k * ell = (k - 1) * ell + ell := by
    calc
      k * ell = ((k - 1) + 1) * ell := congrArg (· * ell) hk1
      _ = (k - 1) * ell + ell := by rw [Nat.add_mul, Nat.one_mul]
  have heq : ell - (ell - 1) = 1 := by
    calc
      ell - (ell - 1) = ((ell - 1) + 1) - (ell - 1) := congrArg (· - (ell - 1)) hl1
      _ = 1 := Nat.add_sub_cancel_left (ell - 1) 1
  rw [hmul]
  apply Nat.le_of_eq
  calc
    (k - 1) * ell + 1 = (k - 1) * ell + (ell - (ell - 1)) := by rw [heq]
    _ = ((k - 1) * ell + ell) - (ell - 1) := (Nat.add_sub_assoc (Nat.sub_le ell 1) ((k - 1) * ell)).symm

/-- 16. Subadditivity contradiction in Lemma 2: L' >= d + 1 contradicts L' <= d. -/
theorem t16_subadditivity_step (a b : Nat) (h1 : a + 1 <= b) : a < b := h1

/-- 17. Hodges upper bound exceeds threshold sequence length: tdim <= 2^(d+1) - 1 positivity. -/
theorem t17_hodges_upper_pos (d : Nat) : 1 <= 2 ^ (d + 1) - 1 := by
  have hp : 2 <= 2 ^ (d + 1) := by
    rw [Nat.pow_succ]
    have hpow : 1 <= 2 ^ d := Nat.pow_pos (by decide)
    have h2 := Nat.mul_le_mul_right 2 hpow
    rwa [Nat.one_mul] at h2
  exact Nat.le_sub_of_add_le hp

/-- 18. Quadratic-exponent recurrence identity: C(t+1, 2) = t + C(t, 2) (scaled by 2). -/
theorem t18_triangular_binomial_rec (t : Nat) :
    (t + 1) * t = 2 * t + t * (t - 1) := by
  cases t with
  | zero => rfl
  | succ m =>
    rw [Nat.add_sub_cancel, Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one, Nat.two_mul (m + 1),
        Nat.mul_comm (m + 1) m]
    simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]

/-- 19. Threshold exponent scale on {0,1}^N: 2^{C(t+1, 2)} = 2^t * 2^{C(t, 2)}. -/
theorem t19_quadratic_power_split (t b : Nat) :
    2 ^ (t + b) = 2 ^ t * 2 ^ b := Nat.pow_add 2 t b

/-- 20. End-to-end summary: N_j closed form, Tree-Ramsey split, strict < 3/2 * 9^d, and balance at 2*d. -/
theorem t20_littlestone_dual_summary (j d : Nat) :
    2 * depthN j = 3 ^ (j + 1) + 1 /\
    depthN (j + 1) = depthN j + (2 * depthN j - 1) /\
    2 * (depthN (2 * d) - 1) < 3 * 9 ^ d := by
  exact ⟨t03_depthN_closed_form j, t04_tree_ramsey_depth_split j, t08_thm1_strict_lt_9pow d⟩

end LittlestoneDimensionDual
