namespace GeneralizedTerao21LinesCounterexample

def pairCount (m : Int) : Int := m * (m - 1) / 2

def tjurinaTerm (m : Int) : Int := (m - 1) * (m - 1)

def jacNu (d tau kappa : Int) : Int :=
  (d - 1) * (d - 1) - tau - kappa * (d - 1 - kappa)

def kummerLines (n k : Nat) : Nat := k * (4 * n + 1) + 3

def kummerMdr0 (n k : Nat) : Nat := 2 * k * n + 1

def kummerMdr1 (n k : Nat) : Nat := 2 * k * n + k + 1

theorem lines_21_pairs_total : 21 * 20 / 2 = 210 := by rfl

theorem lines_21_census_pairs :
    3 * (8 * 7 / 2) + 24 * (3 * 2 / 2) + 54 * (2 * 1 / 2) = 210 := by rfl

theorem lines_21_tjurina_total :
    3 * tjurinaTerm 8 + 24 * tjurinaTerm 3 + 54 * tjurinaTerm 2 = 297 := by rfl

theorem lines_21_nu_minus1_eq_4 : jacNu 21 297 9 = 4 := by rfl

theorem lines_21_nu_generic_eq_3 : jacNu 21 297 10 = 3 := by rfl

theorem lines_21_nu_differs : jacNu 21 297 9 ≠ jacNu 21 297 10 := by decide

theorem lines_21_mdr9_breaks_dp9 : 2 * 9 < 21 - 2 := by decide

theorem lines_21_mdr9_not_semistable : 2 * 9 < 21 - 1 := by decide

theorem lines_21_mdr11_stable : 21 - 1 < 2 * 11 := by decide

theorem splitting_9_11_sum : 9 + 11 = 21 - 1 := by rfl

theorem splitting_10_10_sum : 10 + 10 = 21 - 1 := by rfl

theorem kummer_n2_k2_gives_21 : kummerLines 2 2 = 21 := by rfl

theorem kummer_n2_k2_mdr0_eq_9 : kummerMdr0 2 2 = 9 := by rfl

theorem kummer_n2_k2_mdr1_eq_11 : kummerMdr1 2 2 = 11 := by rfl

theorem kummer_mdr_separation (n k : Nat) (hk : 1 ≤ k) :
    kummerMdr0 n k < kummerMdr1 n k := by
  unfold kummerMdr0 kummerMdr1
  have h : 0 < k := hk
  have h1 : 2 * k * n + 1 = (2 * k * n + 0) + 1 := rfl
  have hlt : 2 * k * n + 0 < 2 * k * n + k := Nat.add_lt_add_left h (2 * k * n)
  exact Nat.add_lt_add_right hlt 1

theorem kummer_mdr0_below_half (n k : Nat) (hk : 2 ≤ k) :
    2 * kummerMdr0 n k < kummerLines n k - 1 := by
  unfold kummerMdr0 kummerLines
  have hadd : k * (4 * n + 1) + 3 - 1 = 4 * k * n + k + 2 := by
    rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc]
    have hm : k * 4 = 4 * k := Nat.mul_comm k 4
    rw [hm]
    rfl
  rw [hadd]
  have h2 : 2 * (2 * k * n + 1) = 4 * k * n + 2 := by
    rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc 2 (2 * k) n, ← Nat.mul_assoc 2 2 k]
  rw [h2]
  have hlt : 4 * k * n + 2 < 4 * k * n + k + 2 := by
    have hk0 : 0 < k := Nat.lt_of_lt_of_le (by decide : 0 < 2) hk
    have h1 : 4 * k * n < 4 * k * n + k := Nat.lt_add_of_pos_right hk0
    exact Nat.add_lt_add_right h1 2
  exact hlt

theorem kummer_mdr1_above_half (n k : Nat) (hk : 2 ≤ k) :
    kummerLines n k - 1 < 2 * kummerMdr1 n k := by
  unfold kummerMdr1 kummerLines
  have hadd : k * (4 * n + 1) + 3 - 1 = 4 * k * n + k + 2 := by
    rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc, Nat.mul_comm k 4]
    rfl
  rw [hadd]
  have h2 : 2 * (2 * k * n + k + 1) = 4 * k * n + k + (k + 2) := by
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_one]
    have h4 : 2 * (2 * k * n) = 4 * k * n := by
      rw [← Nat.mul_assoc 2 (2 * k) n, ← Nat.mul_assoc 2 2 k]
    rw [h4, Nat.two_mul k, Nat.add_assoc (4 * k * n) (k + k) 2, Nat.add_assoc k k 2]
    rw [← Nat.add_assoc (4 * k * n) k (k + 2)]
  rw [h2]
  have hpos : 2 < k + 2 := Nat.add_lt_add_right (Nat.lt_of_lt_of_le (by decide : 0 < 2) hk) 2
  rw [Nat.add_assoc (4 * k * n) k 2]
  exact Nat.add_lt_add_left hpos (4 * k * n + k)

theorem kummer_degree_9_syzygy_mod_2 : (10 - 2) = 8 := by rfl

theorem kummer_degree_16_minus_8 : 16 - 8 = 8 := by rfl

theorem range_d53_starts_at_n2_k6 : 4 * 6 * 2 + 5 = 53 := by rfl

end GeneralizedTerao21LinesCounterexample
