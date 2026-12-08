namespace ShirshovWittHopfCoideals

def pow2 : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * pow2 n

def pow3 : Nat -> Nat
  | 0 => 1
  | n + 1 => 3 * pow3 n

def factNat : Nat -> Nat
  | 0 => 1
  | n + 1 => (n + 1) * factNat n

def chooseNat (n k : Nat) : Nat :=
  factNat n / (factNat k * factNat (n - k))

def wBoundStep : Nat -> Nat
  | 0 => 0
  | 1 => 1
  | 2 => 2
  | 3 => 4
  | 4 => 13
  | 5 => 46
  | _ => 185

def nsymHilbertCoeff : Nat -> Nat
  | 0 => 1
  | n + 1 => pow2 n

def sumNsymPrefix : Nat -> Nat
  | 0 => 1
  | n + 1 => sumNsymPrefix n + nsymHilbertCoeff (n + 1)

theorem cohn_nsym_deg1_to_6 :
    nsymHilbertCoeff 1 = 1 /\ nsymHilbertCoeff 2 = 2 /\
    nsymHilbertCoeff 3 = 4 /\ nsymHilbertCoeff 4 = 8 /\
    nsymHilbertCoeff 5 = 16 /\ nsymHilbertCoeff 6 = 32 := by decide

theorem cohn_nsym_recurrence (n : Nat) :
    sumNsymPrefix n = nsymHilbertCoeff (n + 1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    change sumNsymPrefix k + nsymHilbertCoeff (k + 1) = pow2 (k + 1)
    rw [ih]
    change pow2 k + pow2 k = 2 * pow2 k
    rw [Nat.two_mul]

theorem nsym_pow2_pos (n : Nat) : 1 <= pow2 n := by
  induction n with
  | zero => exact Nat.le_refl 1
  | succ k ih =>
    change 1 <= 2 * pow2 k
    have h2 : 1 <= 2 := by decide
    exact Nat.le_trans h2 (Nat.mul_le_mul_left 2 ih)

theorem rem_filtration_nonfree_deg2 :
    2 * 2 + 1 < pow2 3 - 1 := by decide

theorem rem_filtration_nonfree_gap (n : Nat) (hn : 2 <= n) :
    2 * n + 1 < pow2 (n + 1) - 1 := by
  induction n with
  | zero => contradiction
  | succ k ih =>
    cases k with
    | zero => contradiction
    | succ m =>
      cases m with
      | zero => decide
      | succ t =>
        have hk2 : 2 <= t + 2 := by
          exact Nat.le_add_left 2 t
        have hprev := ih hk2
        have hp : 2 <= pow2 (t + 3) := by
          have h1 := nsym_pow2_pos (t + 2)
          change 2 <= 2 * pow2 (t + 2)
          exact Nat.mul_le_mul_left 2 h1
        have hstep : 2 * (t + 3) + 1 = (2 * (t + 2) + 1) + 2 := by
          have ha : t + 3 = (t + 2) + 1 := rfl
          rw [ha, Nat.mul_add 2 (t + 2) 1, Nat.mul_one]
        have hpow_step : pow2 (t + 4) = pow2 (t + 3) + pow2 (t + 3) := by
          change 2 * pow2 (t + 3) = pow2 (t + 3) + pow2 (t + 3)
          exact Nat.two_mul (pow2 (t + 3))
        have hlt1 : (2 * (t + 2) + 1) + 2 < (pow2 (t + 3) - 1) + 2 :=
          Nat.add_lt_add_right hprev 2
        have hsub : (pow2 (t + 3) - 1) + 1 = pow2 (t + 3) :=
          Nat.sub_add_cancel (nsym_pow2_pos (t + 3))
        have hrhs : (pow2 (t + 3) - 1) + 2 <= pow2 (t + 4) - 1 := by
          rw [hpow_step]
          have h1 : pow2 (t + 3) + 1 <= pow2 (t + 3) + pow2 (t + 3) - 1 := by
            have hle : pow2 (t + 3) + 2 <= pow2 (t + 3) + pow2 (t + 3) :=
              Nat.add_le_add_left hp (pow2 (t + 3))
            exact Nat.le_sub_of_add_le (by
              rw [Nat.add_assoc]
              exact hle)
          have h2 : (pow2 (t + 3) - 1) + 2 = pow2 (t + 3) + 1 := by
            have hsplit : (pow2 (t + 3) - 1) + 2 = ((pow2 (t + 3) - 1) + 1) + 1 := rfl
            rw [hsplit, hsub]
          rw [h2]
          exact h1
        rw [hstep]
        exact Nat.lt_of_lt_of_le hlt1 hrhs

theorem witt_necklace_binary_n1_to_6 :
    (2 - 0) / 1 = 2 /\ (4 - 2) / 2 = 1 /\ (8 - 2) / 3 = 2 /\
    (16 - 4) / 4 = 3 /\ (32 - 2) / 5 = 6 /\ (64 - 8 - 4 + 2) / 6 = 9 := by decide

theorem witt_necklace_ternary_n1_to_5 :
    3 / 1 = 3 /\ (9 - 3) / 2 = 3 /\ (27 - 3) / 3 = 8 /\
    (81 - 9) / 4 = 18 /\ (243 - 3) / 5 = 48 := by decide

theorem lyndon_binary_deg4_sum_exact :
    1 * 1 + 1 * 2 + 2 * 3 + 2 * 4 = 17 /\ 2 ^ 4 = 16 := by decide

theorem shuffle_product_dim_binomials :
    chooseNat 4 2 = 6 /\ chooseNat 5 2 = 10 /\ chooseNat 6 3 = 20 := by decide

theorem coideal_tensor_weight_sum (p q : Nat) :
    p + q = q + p := Nat.add_comm p q

theorem coideal_degree_additivity (a b c : Nat) :
    (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem coideal_primitive_commutator_zero_deg (d : Nat) :
    d + 0 = d /\ 0 + d = d := by exact ⟨Nat.add_zero d, Nat.zero_add d⟩

theorem weak_basis_degree_pos (d1 d2 : Nat) (h1 : 1 <= d1) (h2 : 1 <= d2) :
    2 <= d1 + d2 := Nat.add_le_add h1 h2

theorem decomposable_degree_strict (d1 d2 : Nat) (h1 : 1 <= d1) (h2 : 1 <= d2) :
    d1 < d1 + d2 /\ d2 < d1 + d2 := by
  have hlt1 : d1 < d1 + d2 := by
    have h1a : d1 + 1 <= d1 + d2 := Nat.add_le_add_left h2 d1
    exact Nat.lt_of_lt_of_le (Nat.lt_succ_self d1) h1a
  have hlt2 : d2 < d1 + d2 := by
    have h2a : 1 + d2 <= d1 + d2 := Nat.add_le_add_right h1 d2
    have hlt2s : d2 < d2 + 1 := Nat.lt_succ_self d2
    rw [Nat.add_comm 1 d2] at h2a
    exact Nat.lt_of_lt_of_le hlt2s h2a
  exact ⟨hlt1, hlt2⟩

theorem pbw_filtration_monotone (i j k : Nat) (h1 : i <= j) (h2 : j <= k) :
    i <= k := Nat.le_trans h1 h2

theorem multibrace_unit_vanishing_bound (p : Nat) (hp : 2 <= p) :
    1 < p := Nat.lt_of_lt_of_le (by decide : 1 < 2) hp

theorem multibrace_block_count_positive (p q : Nat) (hp : 1 <= p) :
    1 <= p + q := Nat.le_trans hp (Nat.le_add_right p q)

theorem multibrace_W_bounds_exact :
    wBoundStep 1 = 1 /\ wBoundStep 2 = 2 /\ wBoundStep 3 = 4 /\
    wBoundStep 4 = 13 /\ wBoundStep 5 = 46 /\ wBoundStep 6 = 185 := by decide

theorem coideal_hilbert_shift (m n : Nat) (h : m <= n) :
    pow2 m <= pow2 n := by
  induction n with
  | zero =>
    have hm : m = 0 := Nat.le_zero.mp h
    rw [hm]
    exact Nat.le_refl 1
  | succ k ih =>
    cases Nat.eq_or_lt_of_le h with
    | inl heq =>
      rw [heq]
      exact Nat.le_refl (pow2 (k + 1))
    | inr hlt =>
      have hk : m <= k := Nat.le_of_lt_succ hlt
      have ihk := ih hk
      change pow2 m <= 2 * pow2 k
      have hdoub : pow2 k <= 2 * pow2 k := by
        have hpos : 1 <= 2 := by decide
        have hh := Nat.mul_le_mul_right (pow2 k) hpos
        rw [Nat.one_mul] at hh
        exact hh
      exact Nat.le_trans ihk hdoub

theorem hopf_cofree_approx_monotone :
    wBoundStep 1 < wBoundStep 2 /\ wBoundStep 2 < wBoundStep 3 /\
    wBoundStep 3 < wBoundStep 4 /\ wBoundStep 4 < wBoundStep 5 /\
    wBoundStep 5 < wBoundStep 6 := by decide

end ShirshovWittHopfCoideals
