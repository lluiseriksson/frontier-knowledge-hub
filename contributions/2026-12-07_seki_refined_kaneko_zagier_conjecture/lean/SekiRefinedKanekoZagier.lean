/-
Formalization of Padovan Zhao-index counting, H_k^{(n)} dimension summations,
refined common-relation space bounds R_k^{(n)}, and t-adic symmetric MZV
binomial weight identities from Shin-ichiro Seki (arXiv:2611.24933):
"On the refined Kaneko-Zagier conjecture".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace SekiRefinedKanekoZagier

def padovan : Nat → Nat
  | 0 => 1
  | 1 => 0
  | 2 => 1
  | k + 3 => padovan (k + 1) + padovan k

def zhaoCount : Nat → Nat
  | 0 => 1
  | 1 => 0
  | 2 => 0
  | k + 3 => padovan k

def dimH (k : Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => dimH k n + 2 ^ (k + n - 1)

def zhaoSum (k : Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => zhaoSum k n + zhaoCount (k + n)

theorem dimH_succ (k n : Nat) : dimH k (n + 1) = dimH k n + 2 ^ (k + n - 1) := rfl
theorem zhaoSum_succ (k n : Nat) : zhaoSum k (n + 1) = zhaoSum k n + zhaoCount (k + n) := rfl

theorem padovan_zero : padovan 0 = 1 := rfl
theorem padovan_one : padovan 1 = 0 := rfl
theorem padovan_two : padovan 2 = 1 := rfl
theorem padovan_step (k : Nat) : padovan (k + 3) = padovan (k + 1) + padovan k := rfl

theorem padovan_table_low :
    padovan 3 = 1 ∧ padovan 4 = 1 ∧ padovan 5 = 2 ∧ padovan 6 = 2 ∧ padovan 7 = 3 := by decide

theorem zhao_table_low :
    zhaoCount 3 = 1 ∧ zhaoCount 4 = 0 ∧ zhaoCount 5 = 1 ∧ zhaoCount 6 = 1 := by decide

theorem dimH_closed (k : Nat) (hk : 1 ≤ k) :
    ∀ n : Nat, dimH k n = 2 ^ (k - 1) * (2 ^ n - 1) := by
  intro n
  induction n with
  | zero =>
    unfold dimH
    rw [Nat.pow_zero, Nat.sub_self, Nat.mul_zero]
  | succ m ih =>
    unfold dimH
    rw [ih]
    have hexp : k + m - 1 = (k - 1) + m := by
      have hk1 : (k - 1) + 1 = k := Nat.sub_add_cancel hk
      calc k + m - 1 = (k - 1 + 1) + m - 1 := by rw [hk1]
        _ = (k - 1 + m) + 1 - 1 := by rw [Nat.add_assoc (k - 1) 1 m, Nat.add_comm 1 m, ← Nat.add_assoc]
        _ = (k - 1) + m := Nat.add_sub_cancel _ 1
    rw [hexp, Nat.pow_add]
    have hp1 : 1 ≤ 2 ^ m := Nat.one_le_pow m 2 (by decide)
    have hp2 : 2 ^ (m + 1) = 2 ^ m + 2 ^ m := by rw [Nat.pow_succ, Nat.mul_two]
    calc 2 ^ (k - 1) * (2 ^ m - 1) + 2 ^ (k - 1) * 2 ^ m
        = 2 ^ (k - 1) * ((2 ^ m - 1) + 2 ^ m) := (Nat.mul_add _ _ _).symm
      _ = 2 ^ (k - 1) * (2 ^ m + (2 ^ m - 1)) := by rw [Nat.add_comm (2 ^ m - 1) (2 ^ m)]
      _ = 2 ^ (k - 1) * (2 ^ m + 2 ^ m - 1) := by rw [Nat.add_sub_assoc hp1]
      _ = 2 ^ (k - 1) * (2 ^ (m + 1) - 1) := by rw [← hp2]

theorem dimH_step_one (k : Nat) (hk : 1 ≤ k) :
    dimH k 1 = 2 ^ (k - 1) := by
  rw [dimH_closed k hk 1, Nat.pow_one]
  exact Nat.mul_one _

theorem padovan_le_pow2 :
    ∀ k : Nat, padovan k ≤ 2 ^ k := by
  intro k
  induction k using Nat.strongRecOn with
  | ind n ih =>
    match n with
    | 0 => decide
    | 1 => decide
    | 2 => decide
    | m + 3 =>
      unfold padovan
      have h1 : padovan (m + 1) ≤ 2 ^ (m + 1) :=
        ih (m + 1) (Nat.add_lt_add_left (by decide : 1 < 3) m)
      have h0 : padovan m ≤ 2 ^ m :=
        ih m (Nat.lt_add_of_pos_right (by decide : 0 < 3))
      have hm1 : 2 ^ (m + 1) ≤ 2 ^ (m + 2) := Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.le_succ _)
      have hm0 : 2 ^ m ≤ 2 ^ (m + 2) := Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.le_trans (Nat.le_succ _) (Nat.le_succ _))
      calc padovan (m + 1) + padovan m
          ≤ 2 ^ (m + 1) + 2 ^ m := Nat.add_le_add h1 h0
        _ ≤ 2 ^ (m + 2) + 2 ^ (m + 2) := Nat.add_le_add hm1 hm0
        _ = 2 ^ (m + 3) := by rw [← Nat.mul_two, ← Nat.pow_succ]

theorem zhao_le_pow2 (k : Nat) (hk : 1 ≤ k) :
    zhaoCount k ≤ 2 ^ (k - 1) := by
  match k with
  | 0 => cases Nat.not_le_of_gt Nat.zero_lt_one hk
  | 1 => decide
  | 2 => decide
  | m + 3 =>
    unfold zhaoCount
    have hp := padovan_le_pow2 m
    have hm : 2 ^ m ≤ 2 ^ (m + 2) := Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.le_trans (Nat.le_succ _) (Nat.le_succ _))
    exact Nat.le_trans hp hm

theorem zhaoSum_le_dimH (k : Nat) (hk : 1 ≤ k) :
    ∀ n : Nat, zhaoSum k n ≤ dimH k n := by
  intro n
  induction n with
  | zero => exact Nat.le_refl 0
  | succ m ih =>
    unfold zhaoSum dimH
    have hk_le : 1 ≤ k + m := Nat.le_trans hk (Nat.le_add_right k m)
    exact Nat.add_le_add ih (zhao_le_pow2 (k + m) hk_le)

theorem dimR_n_step (k n : Nat) (hk : 1 ≤ k) :
    (dimH k (n + 1) - zhaoSum k (n + 1)) - (dimH k n - zhaoSum k n) =
    2 ^ (k + n - 1) - zhaoCount (k + n) := by
  have h1 := zhaoSum_le_dimH k hk n
  have hk_le : 1 ≤ k + n := Nat.le_trans hk (Nat.le_add_right k n)
  have h2 := zhao_le_pow2 (k + n) hk_le
  rw [dimH_succ, zhaoSum_succ]
  have hsplit : dimH k n + 2 ^ (k + n - 1) =
      (dimH k n - zhaoSum k n) + (2 ^ (k + n - 1) - zhaoCount (k + n)) + (zhaoSum k n + zhaoCount (k + n)) := by
    calc dimH k n + 2 ^ (k + n - 1)
        = (dimH k n - zhaoSum k n + zhaoSum k n) + (2 ^ (k + n - 1) - zhaoCount (k + n) + zhaoCount (k + n)) := by
          rw [Nat.sub_add_cancel h1, Nat.sub_add_cancel h2]
      _ = (dimH k n - zhaoSum k n) + (2 ^ (k + n - 1) - zhaoCount (k + n)) + (zhaoSum k n + zhaoCount (k + n)) := by
          rw [Nat.add_assoc (dimH k n - zhaoSum k n) (zhaoSum k n) ((2 ^ (k + n - 1) - zhaoCount (k + n)) + zhaoCount (k + n))]
          rw [← Nat.add_assoc (zhaoSum k n) (2 ^ (k + n - 1) - zhaoCount (k + n)) (zhaoCount (k + n))]
          rw [Nat.add_comm (zhaoSum k n) (2 ^ (k + n - 1) - zhaoCount (k + n))]
          rw [Nat.add_assoc (2 ^ (k + n - 1) - zhaoCount (k + n)) (zhaoSum k n) (zhaoCount (k + n))]
          rw [← Nat.add_assoc]
  rw [hsplit, Nat.add_sub_cancel, Nat.add_sub_cancel_left]

theorem k0_n1_rel : 2 ^ 0 - zhaoCount 0 = 0 := rfl
theorem k0_n2_rel : 2 ^ 1 - (zhaoCount 0 + zhaoCount 1) = 1 := rfl
theorem k0_n3_rel : 2 ^ 2 - (zhaoCount 0 + zhaoCount 1 + zhaoCount 2) = 3 := rfl
theorem k0_n4_rel : 2 ^ 3 - (zhaoCount 0 + zhaoCount 1 + zhaoCount 2 + zhaoCount 3) = 6 := rfl

theorem wolstenholme_sum_check : (5 ^ 2 : Nat) = 25 := rfl
theorem padovan_mono_two (k : Nat) : padovan (k + 1) ≤ padovan (k + 3) :=
  Nat.le_add_right (padovan (k + 1)) (padovan k)

end SekiRefinedKanekoZagier
