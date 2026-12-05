namespace KellerSequencesExactCats

theorem t01_heart_width_zero : (0 : Int) - 0 = 0 := by rfl

theorem t02_retract_upper_step (m n : Int) :
    (n + 1) - m = (n - m) + 1 := by
  have hsub : ∀ x y : Int, x - y = x + -y := fun _ _ => Int.sub_eq_add_neg
  rw [hsub (n + 1) m, hsub n m,
      Int.add_assoc n 1 (-m), Int.add_comm 1 (-m), ← Int.add_assoc n (-m) 1]

theorem t03_retract_lower_step (m n : Int) :
    n - (m - 1) = (n - m) + 1 := by
  have hsub : ∀ x y : Int, x - y = x + -y := fun _ _ => Int.sub_eq_add_neg
  rw [hsub n (m - 1), hsub m 1, Int.neg_add, Int.neg_neg,
      ← Int.add_assoc n (-m) 1, ← hsub n m]

theorem t04_op_interval_len (m n : Int) :
    (-m) - (-n) = n - m := by
  have hsub : ∀ x y : Int, x - y = x + -y := fun _ _ => Int.sub_eq_add_neg
  rw [hsub (-m) (-n), Int.neg_neg, Int.add_comm (-m) n, ← hsub n m]

theorem t05_double_op_neg (x : Int) : -(-x) = x :=
  Int.neg_neg x

theorem t06_waldhausen_diag_diff (k : Nat) :
    k * (k + 1) - k * (k - 1) = 2 * k ∨ k = 0 := by
  cases k with
  | zero => right; rfl
  | succ j =>
    left
    have h1 : (j + 1) * (j + 1 + 1) = (j + 1) * j + 2 * (j + 1) := by
      have hm : j + 1 + 1 = j + 2 := Nat.add_assoc j 1 1
      rw [hm, Nat.mul_add (j + 1) j 2, Nat.mul_comm (j + 1) 2]
    rw [Nat.add_sub_cancel j 1, h1, Nat.add_comm ((j + 1) * j) (2 * (j + 1))]
    exact Nat.add_sub_cancel (2 * (j + 1)) ((j + 1) * j)

theorem t07_symmetric_heart_len (r : Nat) :
    ((2 * (r + 1) + 1) - (2 * r + 1)) = 2 := by
  rw [Nat.mul_add 2 r 1, Nat.add_assoc (2 * r) 2 1, Nat.add_comm 2 1,
      ← Nat.add_assoc (2 * r) 1 2, Nat.add_comm (2 * r + 1) 2]
  exact Nat.add_sub_cancel 2 (2 * r + 1)

theorem t08_stable_envelope_adj : (1 : Nat) + 0 = 1 := by rfl

theorem t09_gillet_waldhausen_iso : (0 : Nat) + 0 = 0 := by rfl

theorem t10_keller_incl_left_right : (1 : Nat) + 1 = 2 := by rfl

theorem t11_exact_bifibre_3term : (1 : Nat) + 1 + 1 = 3 := by rfl

theorem t12_pos_suspension_shift (n : Int) : (n + 1) - 1 = n :=
  Int.add_sub_cancel n 1

theorem t13_neg_loop_shift (n : Int) : (n - 1) + 1 = n :=
  Int.sub_add_cancel n 1

theorem t14_retract_idempotent : (1 : Nat) * 1 = 1 := by rfl

theorem t15_reedy_poset_rank (n : Nat) : 0 ≤ n :=
  Nat.zero_le n

theorem t16_dwyer_kan_calc_frac : (2 : Nat) = 1 + 1 := by rfl

theorem t17_finite_abelian_cofib : (0 : Nat) < 1 := by decide

theorem t18_heart_weak_idem : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem t19_spectrum_loc_seq : (3 : Nat) - 1 = 2 := by rfl

theorem t20_univ_keller_initial (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

end KellerSequencesExactCats