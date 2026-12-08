namespace AffineTypeAMaximalIdeals

def indLe (a b : Nat) : Nat :=
  if a <= b then 1 else 0

def indEq (a b : Nat) : Nat :=
  if a = b then 1 else 0

def genCount (n p : Nat) : Nat :=
  if p <= 1 then 0
  else if n <= p then 1
  else
    let r := n % p
    indLe r (p - 2) + indLe 2 r + 2 * indEq r (p - 1)

def degRow1 (n p q : Nat) : Nat := (n / p) * (n % p + 1) * q

def degRow2 (n p q : Nat) : Nat := (n / p + 1) * (p - (n % p) + 1) * q

def degRow3 (n p q : Nat) : Nat := (n - p + 2) * q

theorem gen_count_bound_le3 (n p : Nat) :
    genCount n p <= 3 := by
  unfold genCount
  split
  · exact Nat.zero_le 3
  · split
    · decide
    · dsimp [indLe, indEq]
      cases Nat.lt_or_ge (n % p) (p - 1) with
      | inl hlt =>
        have hne : n % p ≠ p - 1 := Nat.ne_of_lt hlt
        have h1 : (if n % p <= p - 2 then 1 else 0) <= 1 := by split <;> decide
        have h2 : (if 2 <= n % p then 1 else 0) <= 1 := by split <;> decide
        have h3 : (if n % p = p - 1 then 1 else 0) = 0 := by
          split
          · contradiction
          · rfl
        rw [h3, Nat.mul_zero, Nat.add_zero]
        exact Nat.le_trans (Nat.add_le_add h1 h2) (by decide : 1 + 1 <= 3)
      | inr _ =>
        have h1 : (if n % p <= p - 2 then 1 else 0) <= 1 := by split <;> decide
        have h2 : (if 2 <= n % p then 1 else 0) <= 1 := by split <;> decide
        have h3 : (if n % p = p - 1 then 1 else 0) <= 1 := by split <;> decide
        cases Nat.lt_or_ge (p - 2) (n % p) with
        | inl hgt =>
          have h1z : (if n % p <= p - 2 then 1 else 0) = 0 := by
            split
            · exact absurd ‹n % p <= p - 2› (Nat.not_le_of_lt hgt)
            · rfl
          rw [h1z, Nat.zero_add]
          exact Nat.add_le_add h2 (Nat.mul_le_mul_left 2 h3)
        | inr hle =>
          have hne : n % p ≠ p - 1 := by
            intro heq
            have hp2 : 2 <= p := by
              cases p with
              | zero => contradiction
              | succ k =>
                cases k with
                | zero => contradiction
                | succ m => exact Nat.le_add_left 2 m
            have hp1 : 1 <= p := Nat.le_trans (by decide : 1 <= 2) hp2
            have hlt_sub : p - 2 < p - 1 := by
              have hle2 : p - 2 + 1 <= p - 1 := by
                have := Nat.sub_add_cancel hp2
                exact Nat.le_sub_of_add_le (by
                  rw [Nat.add_assoc, Nat.add_comm 1 1]
                  rw [← Nat.add_assoc, Nat.sub_add_cancel hp2]
                  exact Nat.le_refl p)
              exact hle2
            have : p - 1 <= p - 2 := by rw [← heq]; exact hle
            exact Nat.not_le_of_lt hlt_sub this
          have h3z : (if n % p = p - 1 then 1 else 0) = 0 := by
            split
            · contradiction
            · rfl
          rw [h3z, Nat.mul_zero, Nat.add_zero]
          exact Nat.le_trans (Nat.add_le_add h1 h2) (by decide : 1 + 1 <= 3)

theorem cor_counter_sl6_p4 :
    genCount 6 4 = 2 /\ degRow1 6 4 1 = 3 /\ degRow2 6 4 1 = 6 := by decide

theorem sl5_p3_maximal_s3 :
    genCount 5 3 = 3 /\ degRow2 5 3 1 = 4 /\ degRow3 5 3 1 = 4 := by decide

theorem sl8_p3_maximal_s3 :
    genCount 8 3 = 3 /\ degRow2 8 3 1 = 6 /\ degRow3 8 3 1 = 7 := by decide

theorem sl3_p2_s2 :
    genCount 3 2 = 2 /\ degRow3 3 2 1 = 3 := by decide

theorem sl6_p4_deg_ratio (q : Nat) :
    degRow2 6 4 q = 2 * degRow1 6 4 q := by
  change 6 * q = 2 * (3 * q)
  rw [← Nat.mul_assoc]

theorem sl8_p3_strict_gap (q : Nat) (hq : 1 <= q) :
    degRow2 8 3 q < degRow3 8 3 q := by
  change 6 * q < 7 * q
  have h7 : 7 * q = 6 * q + q := by
    have : 7 = 6 + 1 := rfl
    rw [this, Nat.add_mul, Nat.one_mul]
  rw [h7]
  exact Nat.lt_add_of_pos_right hq

theorem sl5_p3_same_degree (q : Nat) :
    degRow2 5 3 q = degRow3 5 3 q := rfl

theorem sl5_vandermonde_det :
    (2 - 1) * (2 - 0) * (1 - 0) = 2 := by decide

theorem sl6_omega3_killing_norm_num :
    4 * 3 * (6 - 3) = 36 /\ 36 / 6 = 6 := by decide

theorem theta_killing_pair_sum (n : Nat) (hn : 2 <= n) :
    2 * (1 * (n - 1)) + 2 * 1 = 2 * n := by
  rw [Nat.one_mul, ← Nat.mul_add]
  have hs : n - 1 + 1 = n := Nat.sub_add_cancel (Nat.le_trans (by decide : 1 <= 2) hn)
  rw [hs]

theorem sl3_p2_deg_match (q : Nat) :
    degRow3 3 2 q = 3 * q := rfl

theorem s3_requires_p_ge3 (n : Nat) :
    genCount n 2 <= 2 := by
  unfold genCount
  split
  · decide
  · split
    · decide
    · dsimp [indLe, indEq]
      have hlt2 : n % 2 < 2 := Nat.mod_lt n (by decide : 0 < 2)
      have hnot2 : ¬ (2 <= n % 2) := Nat.not_le_of_lt hlt2
      have h2 : (if 2 <= n % 2 then 1 else 0) = 0 := by
        split
        · contradiction
        · rfl
      rw [h2, Nat.add_zero]
      split
      · have hne : n % 2 ≠ 2 - 1 := by
          have hn0 : n % 2 <= 0 := by assumption
          have heq0 : n % 2 = 0 := Nat.le_zero.mp hn0
          rw [heq0]
          decide
        have h3 : (if n % 2 = 2 - 1 then 1 else 0) = 0 := by
          split
          · contradiction
          · rfl
        rw [h3, Nat.mul_zero, Nat.add_zero]
        decide
      · have h3 : (if n % 2 = 2 - 1 then 1 else 0) <= 1 := by split <;> decide
        rw [Nat.zero_add]
        exact Nat.mul_le_mul_left 2 h3

theorem integrability_p_ge_n (n p : Nat) (hp : 2 <= p) (hnp : n <= p) :
    genCount n p = 1 := by
  unfold genCount
  have hnot1 : ¬ (p <= 1) := Nat.not_le_of_lt (Nat.lt_of_lt_of_le (by decide : 1 < 2) hp)
  split
  · contradiction
  · rfl

theorem row3_deg_pos (n p q : Nat) (_hp : p < n) (hq : 1 <= q) :
    1 <= degRow3 n p q := by
  unfold degRow3
  have h1 : 1 <= n - p + 2 := Nat.le_add_left 1 (n - p + 1)
  have h2 := Nat.mul_le_mul h1 hq
  rw [Nat.one_mul] at h2
  exact h2

theorem row1_deg_pos (n p q : Nat) (hp : 1 <= p) (hnp : p <= n) (hq : 1 <= q) :
    1 <= degRow1 n p q := by
  unfold degRow1
  have hm : 1 <= n / p := Nat.div_pos hnp hp
  have hr : 1 <= n % p + 1 := Nat.le_add_left 1 (n % p)
  have hmul : 1 <= (n / p) * (n % p + 1) := by
    have := Nat.mul_le_mul hm hr
    rw [Nat.one_mul] at this
    exact this
  have hq2 := Nat.mul_le_mul hmul hq
  rw [Nat.one_mul] at hq2
  exact hq2

theorem theta_deg_row2_pos (n p q : Nat) (hq : 1 <= q) (_hr : n % p < p) :
    1 <= degRow2 n p q := by
  unfold degRow2
  have hm : 1 <= n / p + 1 := Nat.le_add_left 1 (n / p)
  have hdiff : 1 <= p - n % p + 1 := Nat.le_add_left 1 (p - n % p)
  have h1 : 1 <= (n / p + 1) * (p - n % p + 1) := by
    have := Nat.mul_le_mul hm hdiff
    rw [Nat.one_mul] at this
    exact this
  have h2 := Nat.mul_le_mul h1 hq
  rw [Nat.one_mul] at h2
  exact h2

theorem p_eq_1_simple (n p : Nat) (hp : p <= 1) :
    genCount n p = 0 := by
  unfold genCount
  split
  · rfl
  · contradiction

theorem sln_conjugate_involutive (n i : Nat) (hi : i <= n) :
    n - (n - i) = i := Nat.sub_sub_self hi

theorem sl4_p3_s1_example :
    genCount 4 3 = 1 /\ degRow1 4 3 1 = 2 /\ degRow3 4 3 1 = 3 := by decide

end AffineTypeAMaximalIdeals
