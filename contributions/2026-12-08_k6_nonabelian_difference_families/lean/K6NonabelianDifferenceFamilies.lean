namespace K6NonabelianDifferenceFamilies

def admissibleS26 (v : Nat) : Prop := v % 15 = 1 ∨ v % 15 = 6

def dfOrderBalance (f s g n : Nat) : Prop := g - n = 30 * f + 10 * s

def mulZ7Z3 (x y : Nat × Nat) : Nat × Nat :=
  let (u, a) := x
  let (v, b) := y
  let act := if a % 3 = 0 then 1 else if a % 3 = 1 then 2 else 4
  ((u + v * act) % 7, (a + b) % 3)

theorem diff_count_k6 : 6 * 5 = 30 := by decide

theorem short_partial_diff_k6 : 30 / 3 = 10 := by decide

theorem full_partial_diff_k6 : 30 / 1 = 30 := by decide

theorem mod30_of_balance (f s : Nat) :
    (30 * f + 10 * s) % 30 = (10 * s) % 30 := by
  have h1 : (30 * f + 10 * s) % 30 = ((30 * f) % 30 + (10 * s) % 30) % 30 := Nat.add_mod _ _ _
  rw [h1, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod]

theorem mod10_of_balance (f s : Nat) :
    (30 * f + 10 * s) % 10 = 0 := by
  have h1 : 30 * f + 10 * s = 10 * (3 * f + s) := by
    rw [Nat.mul_add, ← Nat.mul_assoc]
  rw [h1, Nat.mul_mod_right]

theorem mod30_nonzero_forces_short (f s : Nat)
    (h : (30 * f + 10 * s) % 30 ≠ 0) : 1 ≤ s := by
  cases s with
  | zero =>
    exfalso
    apply h
    rw [Nat.mul_zero, Nat.add_zero, Nat.mul_mod_right]
  | succ k => exact Nat.succ_le_succ (Nat.zero_le k)

theorem point_regular_mod30_residue (q : Nat) :
    (30 * q + 21 - 1) % 30 = 20 := by
  have h1 : 30 * q + 21 - 1 = 30 * q + 20 := by
    rw [Nat.add_sub_assoc (by decide : 1 ≤ 21)]
  rw [h1, Nat.add_mod, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod]

theorem one_rotational_mod30_residue (q : Nat) :
    (30 * q + 15 - 5) % 30 = 10 := by
  have h1 : 30 * q + 15 - 5 = 30 * q + 10 := by
    rw [Nat.add_sub_assoc (by decide : 5 ≤ 15)]
  rw [h1, Nat.add_mod, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod]

theorem balance_nonzero_s_pos (f s : Nat) (h : (30 * f + 10 * s) % 30 = 10) : 1 ≤ s := by
  cases s with
  | zero =>
    rw [Nat.mul_zero, Nat.add_zero, Nat.mul_mod_right] at h
    contradiction
  | succ k => exact Nat.succ_le_succ (Nat.zero_le k)

theorem balance_res20_forces_s_ge_2 (f s : Nat) (h : (30 * f + 10 * s) % 30 = 20) : 2 ≤ s := by
  rw [mod30_of_balance] at h
  match s with
  | 0 => contradiction
  | 1 => contradiction
  | k + 2 => exact Nat.le_add_left 2 k

theorem admissible_1_mod_15_div_30 (k : Nat) :
    ((15 * k + 1) * (15 * k)) % 30 = 0 := by
  cases Nat.mod_two_eq_zero_or_one k with
  | inl he =>
    have hd : 2 ∣ k := Nat.dvd_of_mod_eq_zero he
    rcases hd with ⟨m, rfl⟩
    have h30 : 15 * (2 * m) = 30 * m := by rw [← Nat.mul_assoc]
    have hmul : (15 * (2 * m) + 1) * (15 * (2 * m)) = 30 * ((15 * (2 * m) + 1) * m) := by
      rw [h30]
      calc
        (30 * m + 1) * (30 * m)
          = (30 * m) * (30 * m + 1) := Nat.mul_comm _ _
        _ = 30 * (m * (30 * m + 1)) := Nat.mul_assoc 30 m _
        _ = 30 * ((30 * m + 1) * m) := by rw [Nat.mul_comm m (30 * m + 1)]
    rw [hmul, Nat.mul_mod_right]
  | inr ho =>
    have hodd : (15 * k + 1) % 2 = 0 := by
      have hk : k = 2 * (k / 2) + 1 := (Nat.div_add_mod k 2).symm.trans (by rw [ho])
      rw [hk, Nat.mul_add, Nat.mul_one]
      have h16 : 15 * (2 * (k / 2)) + 15 + 1 = 2 * (15 * (k / 2) + 8) := by
        rw [Nat.add_assoc (15 * (2 * (k / 2))) 15 1, ← Nat.mul_assoc 15 2 (k / 2),
            Nat.mul_comm 15 2, Nat.mul_assoc 2 15 (k / 2), ← Nat.mul_add 2 (15 * (k / 2)) 8]
      rw [h16, Nat.mul_mod_right]
    have hd : 2 ∣ (15 * k + 1) := Nat.dvd_of_mod_eq_zero hodd
    rcases hd with ⟨m, hm⟩
    rw [hm]
    have hmul : 2 * m * (15 * k) = 30 * (m * k) := by
      calc
        2 * m * (15 * k)
          = 2 * (m * (15 * k)) := Nat.mul_assoc 2 m (15 * k)
        _ = 2 * (15 * k * m) := by rw [Nat.mul_comm m (15 * k)]
        _ = 2 * (15 * (k * m)) := by rw [Nat.mul_assoc 15 k m]
        _ = 30 * (k * m) := (Nat.mul_assoc 2 15 (k * m)).symm
        _ = 30 * (m * k) := by rw [Nat.mul_comm k m]
    rw [hmul, Nat.mul_mod_right]

theorem admissible_6_mod_15_div_30 (k : Nat) :
    ((15 * k + 6) * (15 * k + 5)) % 30 = 0 := by
  have h1 : 15 * k + 6 = 3 * (5 * k + 2) := by rw [Nat.mul_add, ← Nat.mul_assoc]
  have h2 : 15 * k + 5 = 5 * (3 * k + 1) := by rw [Nat.mul_add, ← Nat.mul_assoc]
  rw [h1, h2]
  have h2d : 2 ∣ ((5 * k + 2) * (3 * k + 1)) := by
    cases Nat.mod_two_eq_zero_or_one k with
    | inl hk =>
      have hd : 2 ∣ k := Nat.dvd_of_mod_eq_zero hk
      rcases hd with ⟨m, rfl⟩
      refine ⟨(5 * m + 1) * (3 * (2 * m) + 1), ?_⟩
      have h5 : 5 * (2 * m) + 2 = 2 * (5 * m + 1) := by
        rw [Nat.mul_add, ← Nat.mul_assoc 5 2 m, Nat.mul_comm 5 2, Nat.mul_assoc 2 5 m]
      rw [h5, Nat.mul_assoc]
    | inr hk =>
      have hk1 : (3 * k + 1) % 2 = 0 := by
        have hk2 : k = 2 * (k / 2) + 1 := (Nat.div_add_mod k 2).symm.trans (by rw [hk])
        rw [hk2, Nat.mul_add, Nat.mul_one]
        have h3 : 3 * (2 * (k / 2)) + 3 + 1 = 2 * (3 * (k / 2) + 2) := by
          rw [Nat.add_assoc (3 * (2 * (k / 2))) 3 1, ← Nat.mul_assoc 3 2 (k / 2),
              Nat.mul_comm 3 2, Nat.mul_assoc 2 3 (k / 2), ← Nat.mul_add 2 (3 * (k / 2)) 2]
        rw [h3, Nat.mul_mod_right]
      have hd : 2 ∣ (3 * k + 1) := Nat.dvd_of_mod_eq_zero hk1
      rcases hd with ⟨m, hm⟩
      rw [hm]
      refine ⟨(5 * k + 2) * m, ?_⟩
      rw [Nat.mul_comm (5 * k + 2) (2 * m), Nat.mul_assoc 2 m (5 * k + 2), Nat.mul_comm m (5 * k + 2)]
  rcases h2d with ⟨t, ht⟩
  have hmul : 3 * (5 * k + 2) * (5 * (3 * k + 1)) = 30 * t := by
    calc
      3 * (5 * k + 2) * (5 * (3 * k + 1))
        = 3 * ((5 * k + 2) * (5 * (3 * k + 1))) := Nat.mul_assoc 3 _ _
      _ = 3 * (5 * (3 * k + 1) * (5 * k + 2)) := by rw [Nat.mul_comm (5 * k + 2) (5 * (3 * k + 1))]
      _ = 3 * (5 * ((3 * k + 1) * (5 * k + 2))) := by rw [Nat.mul_assoc 5 (3 * k + 1) (5 * k + 2)]
      _ = 15 * ((5 * k + 2) * (3 * k + 1)) := by
          rw [← Nat.mul_assoc 3 5 _, Nat.mul_comm (3 * k + 1) (5 * k + 2)]
      _ = 15 * (2 * t) := by rw [ht]
      _ = 30 * t := (Nat.mul_assoc 15 2 t).symm
  rw [hmul, Nat.mul_mod_right]

theorem z7z3_mul_assoc_example :
    mulZ7Z3 (mulZ7Z3 (1, 1) (2, 1)) (3, 1) =
    mulZ7Z3 (1, 1) (mulZ7Z3 (2, 1) (3, 1)) := by decide

theorem z7z3_order_3_generator :
    mulZ7Z3 (0, 1) (mulZ7Z3 (0, 1) (0, 1)) = (0, 0) := by decide

theorem z7z3_nonnormal_witness :
    mulZ7Z3 (6, 0) (mulZ7Z3 (0, 1) (1, 0)) ≠ (0, 0) ∧
    mulZ7Z3 (6, 0) (mulZ7Z3 (0, 1) (1, 0)) ≠ (0, 1) ∧
    mulZ7Z3 (6, 0) (mulZ7Z3 (0, 1) (1, 0)) ≠ (0, 2) := by decide

theorem point_regular_111_balance :
    dfOrderBalance 3 2 111 1 := by
  unfold dfOrderBalance; decide

theorem one_rotational_135_balance :
    dfOrderBalance 4 1 135 5 := by
  unfold dfOrderBalance; decide

theorem exclude_81_mod30 : (81 - 1) % 30 = 20 := by decide

theorem exclude_75_105_mod30 : (75 - 5) % 30 = 10 ∧ (105 - 5) % 30 = 10 := by decide

theorem mod30_full_condition_A1 : 31 % 30 = 1 ∧ 61 % 30 = 1 ∧ 37 % 30 = 7 := by decide

end K6NonabelianDifferenceFamilies
