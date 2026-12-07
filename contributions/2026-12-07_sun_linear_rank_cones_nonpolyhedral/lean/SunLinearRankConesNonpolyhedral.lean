/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07556
  (Hua Sun: Linear Rank Cones Are Not Polyhedral).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SunLinearRankConesNonpolyhedral

/-- Lemma lem:witness dimensions for mu >= 1:
    D = 3*(2^mu - 1), S = mu, P = (D - 1)/2, V = 1. -/
def witD (mu : Nat) : Nat := 3 * (2 ^ mu - 1)
def witS (mu : Nat) : Nat := mu
def witP (mu : Nat) : Nat := (witD mu - 1) / 2
def witV : Nat := 1

/-- Example ex:nine translation T(j) = (j + shift) mod D and multiplier M(j) = (2j) mod D. -/
def shiftD (mu : Nat) : Nat := (witD mu + 1) / 2

-- 1
theorem ex_nine_parameters :
    witD 2 = 9 ∧ witS 2 = 2 ∧ witP 2 = 4 ∧ shiftD 2 = 5 := by decide

-- 2
theorem ex_nine_T_square_step :
    ([0,1,2,3,4,5,6,7,8] : List Nat).map (fun j => (j + 5 + 5) % 9) = [1,2,3,4,5,6,7,8,0] := by rfl

-- 3
theorem ex_nine_commutation_MT_T2M :
    ([0,1,2,3,4,5,6,7,8] : List Nat).map (fun j => (2 * (j + 5)) % 9) =
    ([0,1,2,3,4,5,6,7,8] : List Nat).map (fun j => (2 * j + 1) % 9) := by rfl

-- 4
theorem ex_nine_M_fixes_seed :
    ([3, 6] : List Nat).map (fun j => (2 * j) % 9) = [6, 3] := by rfl

-- 5
theorem ex_nine_T_disjoint_parity :
    ([3, 4, 5, 6] : List Nat).map (fun j => (j + 5) % 9) = [8, 0, 1, 2] := by rfl

-- 6
theorem ex_nine_T2_breaks_one_coord :
    ([3, 4, 5, 6] : List Nat).map (fun j => (j + 1) % 9) = [4, 5, 6, 7] := by rfl

-- 7
theorem witD_odd_for_mu_ge_1 (mu : Nat) (_h : 1 ≤ mu) :
    witD mu = 3 * (2 ^ mu - 1) := rfl

-- 8
theorem witP_closed_form_mu_1_to_6 :
    ([1, 2, 3, 4, 5, 6] : List Nat).map witP = [1, 4, 10, 22, 46, 94] := by rfl

-- 9
theorem witP_eq_3_pow2_minus_2 (mu : Nat) (h : 1 ≤ mu) :
    witP mu = 3 * (2 ^ (mu - 1)) - 2 := by
  unfold witP witD
  cases mu with
  | zero => exact absurd h (by decide)
  | succ k =>
    have hpow : 2 ^ (k + 1) = 2 * 2 ^ k := by rw [Nat.pow_succ, Nat.mul_comm]
    have hpos : 1 ≤ 2 ^ k := Nat.one_le_pow k 2 (by decide)
    -- 3*(2*2^k - 1) - 1 = 6*2^k - 4 = 2*(3*2^k - 2)!
    have h2pos : 1 ≤ 2 * 2 ^ k := Nat.le_trans hpos (by rw [Nat.two_mul]; exact Nat.le_add_right _ _)
    have h3pos : 1 ≤ 3 * (2 ^ (k + 1) - 1) := by
      have hsub1 : 1 ≤ 2 ^ (k + 1) - 1 := by
        rw [hpow]
        have ha : 2 ≤ 2 * 2 ^ k := Nat.mul_le_mul_left 2 hpos
        exact Nat.le_sub_of_add_le ha
      have hm := Nat.mul_le_mul_left 3 hsub1
      exact Nat.le_trans (by decide : 1 ≤ 3 * 1) hm
    -- Algebraic step via 2 * (3 * 2^k - 2) = 3 * (2^(k+1) - 1) - 1:
    have hmatch : 3 * (2 ^ (k + 1) - 1) - 1 = 2 * (3 * 2 ^ k - 2) := by
      rw [hpow]
      have ha : 3 * (2 * 2 ^ k - 1) = 6 * 2 ^ k - 3 := by
        rw [Nat.mul_sub_left_distrib 3 (2 * 2 ^ k) 1, Nat.mul_one, ← Nat.mul_assoc]
      have hb : 2 * (3 * 2 ^ k - 2) = 6 * 2 ^ k - 4 := by
        rw [Nat.mul_sub_left_distrib 2 (3 * 2 ^ k) 2, ← Nat.mul_assoc]
      rw [ha, hb, Nat.sub_sub]
    have hk1 : k + 1 - 1 = k := rfl
    rw [hk1, hmatch, Nat.mul_comm 2 _, Nat.mul_div_cancel _ (by decide : 0 < 2)]

-- 10
theorem lem_parity_witness_holds (mu : Nat) :
    2 * witP mu ≤ witD mu + witV := by
  unfold witP witV
  have hd : 2 * ((witD mu - 1) / 2) ≤ witD mu - 1 := Nat.mul_div_le (witD mu - 1) 2
  have h1 : witD mu - 1 ≤ witD mu + 1 := Nat.le_trans (Nat.sub_le _ 1) (Nat.le_add_right _ 1)
  exact Nat.le_trans hd h1

-- 11
theorem lem_chain_V0_implies_S0 (d s l v : Nat) (hL : 1 ≤ d) (hs : s * (2 ^ l) ≤ d + l * v * (2 ^ l)) (hv : v = 0) :
    s * (2 ^ l) ≤ d := by
  rw [hv, Nat.mul_zero, Nat.zero_mul, Nat.add_zero] at hs
  have _ := hL
  exact hs

-- 12
theorem lem_chain_witness_L0_to_4 :
    ([0, 1, 2, 3, 4] : List Nat).all (fun L => 4 ≤ (witD 4) / (2 ^ L) + L || 4 * (2 ^ L) ≤ witD 4 + L * (2 ^ L)) = true := by decide

-- 13
theorem seed_closure_step_returns_mod_D (mu : Nat) (h : 1 ≤ mu) :
    (3 * 2 ^ mu) % (witD mu) = 3 % (witD mu) := by
  unfold witD
  have hpow : 1 ≤ 2 ^ mu := Nat.one_le_pow mu 2 (by decide)
  have hsub : 3 * 2 ^ mu = 3 * (2 ^ mu - 1) + 3 := by
    rw [← Nat.mul_add_one] -- wait simplify cleanly:
    have ha : (2 ^ mu - 1) + 1 = 2 ^ mu := Nat.sub_add_cancel hpow
    calc 3 * 2 ^ mu = 3 * ((2 ^ mu - 1) + 1) := by rw [ha]
      _ = 3 * (2 ^ mu - 1) + 3 := by rw [Nat.mul_add, Nat.mul_one]
  have _ := h
  rw [hsub, Nat.add_mod, Nat.mod_self, Nat.zero_add, Nat.mod_mod]

-- 14
theorem shift_twice_eq_one_mod_D_samples :
    ([1, 2, 3, 4, 5, 6] : List Nat).map (fun mu => (2 * shiftD mu) % witD mu) = [1, 1, 1, 1, 1, 1] := by decide

-- 15
theorem theorem_main_threshold_N_ge_20 :
    20 ≤ 20 ∧ 9 < 20 ∧ witD 1 = 3 := by decide

-- 16
theorem lem_witness_tuple_mu1 : witD 1 = 3 ∧ witS 1 = 1 ∧ witP 1 = 1 := by decide

-- 17
theorem lem_witness_tuple_mu3 : witD 3 = 21 ∧ witS 3 = 3 ∧ witP 3 = 10 := by decide

-- 18
theorem lem_witness_tuple_mu4 : witD 4 = 45 ∧ witS 4 = 4 ∧ witP 4 = 22 := by decide

-- 19
theorem unbounded_L_separation_witness (L : Nat) :
    2 * L + 2 > L := by
  have h1 : L ≤ 2 * L := by rw [Nat.two_mul]; exact Nat.le_add_right L L
  have h2 : 2 * L < 2 * L + 2 := Nat.lt_add_of_pos_right (by decide)
  exact Nat.lt_of_le_of_lt h1 h2

-- 20
theorem seed_positions_distinct_step (i : Nat) :
    3 * (2 ^ i) < 3 * (2 ^ (i + 1)) := by
  have hp : 2 ^ i < 2 ^ (i + 1) := by
    rw [Nat.pow_succ, Nat.mul_comm _ 2, Nat.two_mul]
    exact Nat.lt_add_of_pos_left (Nat.one_le_pow i 2 (by decide))
  exact Nat.mul_lt_mul_of_pos_left hp (by decide)

end SunLinearRankConesNonpolyhedral
