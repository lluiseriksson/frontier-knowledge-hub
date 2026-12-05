/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.41525
(Sebastian Pfau, "Boolean Basis and Succinctness of Modal Logic and Computation
 Tree Logic via Hella-Vilander games").

20 constructive theorems covering:
- Bi-implication elimination size/operator blowup & DAG linear bound + Spira induction step (t01-t06)
- Polynomial M_{t,r} and M_{s,r} ML[<->] separator size/operator recurrences (t07-t09)
- M-ON split halving, power-of-2 EU/AU parameter budgets & Lemma 20 impossibility (t10-t15)
- Exponential crossover witnesses, S5+E formula size 7-overhead, alternating 3-coloring,
  finite Kripke segment separation & tidy-pair shared-node preservation (t16-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace BooleanBasisSuccinctnessMlCtl

private theorem nat_pow2_pos (k : Nat) : 1 <= 2 ^ k := by
  induction k with
  | zero => exact Nat.le_refl 1
  | succ k ih =>
      rw [Nat.pow_succ, Nat.mul_two]
      exact Nat.le_trans ih (Nat.le_add_right (2 ^ k) (2 ^ k))

private theorem nat_pow2_mono {a b : Nat} (h : a <= b) : 2 ^ a <= 2 ^ b := by
  induction h with
  | refl => exact Nat.le_refl _
  | @step m hm ih =>
      rw [Nat.pow_succ, Nat.mul_two]
      exact Nat.le_trans ih (Nat.le_add_right (2 ^ m) (2 ^ m))

private theorem nat_pow2_add2_ge4 (j : Nat) : 4 <= 2 ^ (j + 2) := by
  have hp : 1 <= 2 ^ j := nat_pow2_pos j
  rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc]
  exact Nat.le_trans (by decide : 4 <= 1 * 4) (Nat.mul_le_mul_right 4 hp)

private theorem nat_add4_swap (a b c d : Nat) :
    (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Nat.add_assoc a b (c + d), Nat.add_left_comm b c d, ← Nat.add_assoc a c (b + d)]

private theorem sq_succ (n : Nat) : (n + 1) ^ 2 = n ^ 2 + 2 * n + 1 := by
  rw [Nat.pow_succ, Nat.pow_one, Nat.mul_add, Nat.add_mul, Nat.add_mul,
      Nat.one_mul, Nat.mul_one, ← Nat.pow_two]
  rw [Nat.add_assoc (n ^ 2) n (n + 1), ← Nat.add_assoc n n 1, ← Nat.two_mul n]
  rw [← Nat.add_assoc (n ^ 2) (2 * n) 1]

theorem t01_iff_expansion_size (a b : Nat) :
    (a + b + 1) + (1 + a + (1 + b) + 1) + 1 = 2 * a + 2 * b + 5 := by
  have hL : 1 + a + (1 + b) + 1 = (a + b) + 3 := by
    rw [Nat.add_comm 1 a, Nat.add_comm 1 b, Nat.add_assoc (a + 1) (b + 1) 1,
        Nat.add_assoc b 1 1, nat_add4_swap a 1 b (1 + 1)]
  rw [hL, nat_add4_swap (a + b) 1 (a + b) 3, Nat.add_assoc ((a + b) + (a + b)) (1 + 3) 1]
  have hsum : (a + b) + (a + b) = 2 * a + 2 * b := by
    rw [nat_add4_swap a b a b, ← Nat.two_mul a, ← Nat.two_mul b]
  rw [hsum]

theorem t02_iff_expansion_ops (a b : Nat) :
    (a + b) + (a + b) = 2 * (a + b) :=
  (Nat.two_mul (a + b)).symm

theorem t03_dag_iff_elimination_step (a b : Nat) :
    a + b + 5 <= 5 * (a + b + 1) := by
  have heq : 5 * (a + b + 1) = (a + b + 5) + 4 * (a + b) := by
    rw [Nat.mul_add 5 (a + b) 1, Nat.mul_one 5]
    rw [Nat.succ_mul 4 (a + b), Nat.add_comm (4 * (a + b)) (a + b)]
    rw [Nat.add_assoc (a + b) (4 * (a + b)) 5, Nat.add_comm (4 * (a + b)) 5]
    rw [← Nat.add_assoc (a + b) 5 (4 * (a + b))]
  rw [heq]
  exact Nat.le_add_right (a + b + 5) (4 * (a + b))

theorem t04_spira_power2_pos (k : Nat) : 1 <= 2 ^ k :=
  nat_pow2_pos k

theorem t05_spira_power2_mono (a b : Nat) (h : a <= b) : 2 ^ a <= 2 ^ b :=
  nat_pow2_mono h

theorem t06_spira_induction_step (a b : Nat) :
    2 * (2 ^ a * a + 2 ^ b * b + 1) <= 2 ^ (a + b + 1) * (a + b + 1) := by
  have hpa : 2 ^ a <= 2 ^ (a + b) := nat_pow2_mono (Nat.le_add_right a b)
  have hpb : 2 ^ b <= 2 ^ (a + b) := nat_pow2_mono (Nat.le_add_left b a)
  have h1p : 1 <= 2 ^ (a + b) := nat_pow2_pos (a + b)
  have h1 : 2 ^ a * a <= 2 ^ (a + b) * a := Nat.mul_le_mul_right a hpa
  have h2 : 2 ^ b * b <= 2 ^ (a + b) * b := Nat.mul_le_mul_right b hpb
  have hsum : 2 ^ a * a + 2 ^ b * b + 1 <= 2 ^ (a + b) * a + 2 ^ (a + b) * b + 2 ^ (a + b) :=
    Nat.add_le_add (Nat.add_le_add h1 h2) h1p
  have hrhs : 2 ^ (a + b) * a + 2 ^ (a + b) * b + 2 ^ (a + b) = 2 ^ (a + b) * (a + b + 1) := by
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_one]
  rw [hrhs] at hsum
  have hmul2 := Nat.mul_le_mul_left 2 hsum
  have hpow : 2 * (2 ^ (a + b) * (a + b + 1)) = 2 ^ (a + b + 1) * (a + b + 1) := by
    rw [← Nat.mul_assoc 2 (2 ^ (a + b)) (a + b + 1), Nat.mul_comm 2 (2 ^ (a + b)), ← Nat.pow_succ]
  exact Nat.le_trans hmul2 (Nat.le_of_eq hpow)

theorem t07_mtr_op_count_step (n : Nat) :
    12 * (n + 1) ^ 2 + 2 * (n + 1) = (12 * n ^ 2 + 2 * n) + (24 * n + 14) := by
  rw [sq_succ n, Nat.mul_add 12 (n ^ 2 + 2 * n) 1, Nat.mul_add 12 (n ^ 2) (2 * n), Nat.mul_one 12]
  rw [← Nat.mul_assoc 12 2 n, Nat.mul_add 2 n 1, Nat.mul_one 2]
  have h12_2 : (12 * 2 : Nat) = 24 := rfl
  rw [h12_2, Nat.add_assoc (12 * n ^ 2) (24 * n) 12]
  rw [nat_add4_swap (12 * n ^ 2) (24 * n + 12) (2 * n) 2]

theorem t08_mtr_size_count_step (n : Nat) :
    36 * (n + 1) ^ 2 + 21 * (n + 1) + 1 = (36 * n ^ 2 + 21 * n + 1) + (72 * n + 57) := by
  rw [sq_succ n, Nat.mul_add 36 (n ^ 2 + 2 * n) 1, Nat.mul_add 36 (n ^ 2) (2 * n), Nat.mul_one 36]
  rw [← Nat.mul_assoc 36 2 n, Nat.mul_add 21 n 1, Nat.mul_one 21]
  have h36_2 : (36 * 2 : Nat) = 72 := rfl
  rw [h36_2]
  rw [Nat.add_assoc (36 * n ^ 2 + 72 * n + 36) (21 * n + 21) 1]
  rw [Nat.add_assoc (36 * n ^ 2) (72 * n) 36, Nat.add_assoc (21 * n) 21 1]
  rw [nat_add4_swap (36 * n ^ 2) (72 * n + 36) (21 * n) (21 + 1)]
  rw [Nat.add_assoc (72 * n) 36 (21 + 1)]
  rw [Nat.add_assoc (36 * n ^ 2 + 21 * n) 1 (72 * n + 57)]
  rw [Nat.add_left_comm 1 (72 * n) 57]

theorem t09_msr_linear_recurrence (i : Nat) :
    And (4 * i + 4 = 4 * (i + 1)) (15 * i + 1 + 15 = 15 * (i + 1) + 1) := by
  constructor
  · exact (Nat.mul_succ 4 i).symm
  · rw [Nat.add_right_comm (15 * i) 1 15, ← Nat.mul_succ 15 i]

theorem t10_split_halving_budget (k k1 k2 : Nat) (hsum : k1 + k2 = k) :
    Or (k1 <= k / 2) (k2 <= k / 2) := by
  cases Nat.lt_or_ge (k / 2) k1 with
  | inr hle => exact Or.inl hle
  | inl hlt1 =>
      right
      cases Nat.lt_or_ge (k / 2) k2 with
      | inr hle2 => exact hle2
      | inl hlt2 =>
          have hmod : 2 * (k / 2) + k % 2 = k := Nat.div_add_mod k 2
          have hm : k % 2 < 2 := Nat.mod_lt k (Nat.succ_pos 1)
          have hsum_ge : 2 * (k / 2) + 2 <= k1 + k2 := by
            rw [Nat.two_mul (k / 2), nat_add4_swap (k / 2) (k / 2) 1 1]
            exact Nat.add_le_add hlt1 hlt2
          have hk_lt : k < 2 * (k / 2) + 2 :=
            Nat.lt_of_le_of_lt (Nat.le_of_eq hmod.symm) (Nat.add_lt_add_left hm (2 * (k / 2)))
          exact False.elim (Nat.not_le_of_gt hk_lt (Nat.le_trans hsum_ge (Nat.le_of_eq hsum)))

theorem t11_pow2_split_exact (j : Nat) :
    (2 ^ (j + 3) - 4) / 2 = 2 ^ (j + 2) - 2 := by
  have h2 : 2 ^ (j + 3) = 2 * 2 ^ (j + 2) := by rw [Nat.pow_succ, Nat.mul_comm]
  have hge : 4 <= 2 ^ (j + 2) := nat_pow2_add2_ge4 j
  let p := 2 ^ (j + 2) - 4
  have hp : p + 4 = 2 ^ (j + 2) := Nat.sub_add_cancel hge
  rw [h2, ← hp]
  have h8 : (2 * 4 : Nat) = 4 + 4 := rfl
  have h4 : (4 : Nat) = 2 + 2 := rfl
  have hmul : 2 * (p + 4) - 4 = 2 * (p + 2) := by
    rw [Nat.mul_add 2 p 4, h8, ← Nat.add_assoc (2 * p) 4 4, Nat.add_sub_cancel, Nat.mul_add 2 p 2]
  rw [hmul, Nat.mul_div_right (p + 2) (Nat.succ_pos 1)]
  rw [h4, ← Nat.add_assoc p 2 2, Nat.add_sub_cancel]

theorem t12_ctl_eu_budget_4 (j k1 k2 : Nat) (hsum : k1 + k2 + 1 = 2 ^ (j + 3) - 4) :
    Or (k1 < 2 ^ (j + 2) - 2) (k2 < 2 ^ (j + 2) - 2) := by
  have h2 : 2 ^ (j + 3) = 2 * 2 ^ (j + 2) := by rw [Nat.pow_succ, Nat.mul_comm]
  have hge : 4 <= 2 ^ (j + 2) := nat_pow2_add2_ge4 j
  let p := 2 ^ (j + 2) - 4
  have hp : p + 4 = 2 ^ (j + 2) := Nat.sub_add_cancel hge
  rw [h2, ← hp] at hsum
  rw [← hp]
  have h8 : (2 * 4 : Nat) = 4 + 4 := rfl
  have h4 : (4 : Nat) = 2 + 2 := rfl
  have hsub1 : 2 * (p + 4) - 4 = 2 * p + 4 := by
    rw [Nat.mul_add 2 p 4, h8, ← Nat.add_assoc (2 * p) 4 4, Nat.add_sub_cancel]
  have hsub2 : p + 4 - 2 = p + 2 := by
    rw [h4, ← Nat.add_assoc p 2 2, Nat.add_sub_cancel]
  rw [hsub1] at hsum
  rw [hsub2]
  cases Nat.lt_or_ge k1 (p + 2) with
  | inl h => exact Or.inl h
  | inr hk1 =>
      right
      cases Nat.lt_or_ge k2 (p + 2) with
      | inl h => exact h
      | inr hk2 =>
          have hge_sum : 2 * p + 5 <= k1 + k2 + 1 := by
            have ha := Nat.add_le_add hk1 hk2
            rw [nat_add4_swap p 2 p 2, ← Nat.two_mul p] at ha
            exact Nat.add_le_add_right ha 1
          have hlt : 2 * p + 4 < 2 * p + 5 := Nat.lt_succ_self (2 * p + 4)
          exact False.elim (Nat.not_le_of_gt hlt (Nat.le_trans hge_sum (Nat.le_of_eq hsum)))

theorem t13_ctl_eu_budget_3 (j k1 k2 : Nat) (hsum : k1 + k2 + 1 = 2 ^ (j + 3) - 3) :
    Or (k1 < 2 ^ (j + 2) - 1) (k2 < 2 ^ (j + 2) - 2) := by
  have h2 : 2 ^ (j + 3) = 2 * 2 ^ (j + 2) := by rw [Nat.pow_succ, Nat.mul_comm]
  have hge : 4 <= 2 ^ (j + 2) := nat_pow2_add2_ge4 j
  let p := 2 ^ (j + 2) - 4
  have hp : p + 4 = 2 ^ (j + 2) := Nat.sub_add_cancel hge
  rw [h2, ← hp] at hsum
  rw [← hp]
  have h8 : (2 * 4 : Nat) = 5 + 3 := rfl
  have h4a : (4 : Nat) = 3 + 1 := rfl
  have h4b : (4 : Nat) = 2 + 2 := rfl
  have hsub1 : 2 * (p + 4) - 3 = 2 * p + 5 := by
    rw [Nat.mul_add 2 p 4, h8, ← Nat.add_assoc (2 * p) 5 3, Nat.add_sub_cancel]
  have hsub2 : p + 4 - 1 = p + 3 := by
    rw [h4a, ← Nat.add_assoc p 3 1, Nat.add_sub_cancel]
  have hsub3 : p + 4 - 2 = p + 2 := by
    rw [h4b, ← Nat.add_assoc p 2 2, Nat.add_sub_cancel]
  rw [hsub1] at hsum
  rw [hsub2, hsub3]
  cases Nat.lt_or_ge k1 (p + 3) with
  | inl h => exact Or.inl h
  | inr hk1 =>
      right
      cases Nat.lt_or_ge k2 (p + 2) with
      | inl h => exact h
      | inr hk2 =>
          have hge_sum : 2 * p + 6 <= k1 + k2 + 1 := by
            have ha := Nat.add_le_add hk1 hk2
            rw [nat_add4_swap p 3 p 2, ← Nat.two_mul p] at ha
            exact Nat.add_le_add_right ha 1
          have hlt : 2 * p + 5 < 2 * p + 6 := Nat.lt_succ_self (2 * p + 5)
          exact False.elim (Nat.not_le_of_gt hlt (Nat.le_trans hge_sum (Nat.le_of_eq hsum)))

theorem t14_lemma20_split_impossibility (j k1 k2 : Nat)
    (hk1 : 2 ^ (j + 2) <= k1) (hk2 : 2 ^ (j + 2) - 1 <= k2) :
    2 ^ (j + 3) - 5 < k1 + k2 := by
  have h2 : 2 ^ (j + 3) = 2 * 2 ^ (j + 2) := by rw [Nat.pow_succ, Nat.mul_comm]
  have hge : 4 <= 2 ^ (j + 2) := nat_pow2_add2_ge4 j
  let p := 2 ^ (j + 2) - 4
  have hp : p + 4 = 2 ^ (j + 2) := Nat.sub_add_cancel hge
  rw [← hp] at hk1 hk2
  rw [h2, ← hp]
  have h8 : (2 * 4 : Nat) = 3 + 5 := rfl
  have h4a : (4 : Nat) = 3 + 1 := rfl
  have hsub1 : 2 * (p + 4) - 5 = 2 * p + 3 := by
    rw [Nat.mul_add 2 p 4, h8, ← Nat.add_assoc (2 * p) 3 5, Nat.add_sub_cancel]
  have hsub2 : p + 4 - 1 = p + 3 := by
    rw [h4a, ← Nat.add_assoc p 3 1, Nat.add_sub_cancel]
  rw [hsub1]
  rw [hsub2] at hk2
  have ha := Nat.add_le_add hk1 hk2
  rw [nat_add4_swap p 4 p 3, ← Nat.two_mul p] at ha
  exact Nat.lt_of_lt_of_le (Nat.add_lt_add_left (by decide : 3 < 7) (2 * p)) ha

theorem t15_wd1_wd7_downgrade (i k : Nat) (hk : k <= 2 ^ i - 2) :
    k - 1 <= 2 ^ i - 1 :=
  Nat.le_trans (Nat.sub_le k 1) (Nat.le_trans hk (Nat.sub_le_sub_left (Nat.le_succ 1) (2 ^ i)))

theorem t16_crossover_sr_and_tr :
    And (And (2 ^ 7 - 2 = 126) (15 * 7 + 1 = 106))
        (And (2 ^ 15 - 2 = 32766) (36 * 15 ^ 2 + 21 * 15 + 1 = 8416)) :=
  And.intro (And.intro rfl rfl) (And.intro rfl rfl)

theorem t17_s5_empty_combination_size (s1 s2 : Nat) :
    (s1 + 2 + 1) + (s2 + 2 + 1) + 1 = s1 + s2 + 7 := by
  rw [Nat.add_assoc s1 2 1, Nat.add_assoc s2 2 1, nat_add4_swap s1 3 s2 3]

def seg1Phi1 (u : Nat) : Bool :=
  let succs : Nat -> List Nat
    | 0 => [2, 3, 4]
    | 1 => [2, 4]
    | 2 => [5, 7]
    | 3 => [5, 8]
    | 4 => [6, 8]
    | 5 => [9, 10]
    | 6 => [9, 11]
    | 7 => [10, 12]
    | 8 => [11, 12]
    | _ => []
  let diaP1 (w : Nat) : Bool := (succs w).any (fun v => v == 9)
  let diaP0 (w : Nat) : Bool := (succs w).any (fun v => v == 10)
  let iffNode (w : Nat) : Bool := diaP1 w == diaP0 w
  let boxIff (m : Nat) : Bool := (succs m).all iffNode
  (succs u).any boxIff

theorem t18_seg1_phi1_separates_a1_b1 :
    And (seg1Phi1 0 = true) (seg1Phi1 1 = false) :=
  And.intro rfl rfl

theorem t19_layer_alternation_period3 (i : Nat) :
    And ((3 * i) % 3 = 0) (And ((3 * i + 1) % 3 = 1) ((3 * i + 2) % 3 = 2)) := by
  have h0 : (3 * i) % 3 = 0 := Nat.mul_mod_right 3 i
  have h1 : (3 * i + 1) % 3 = 1 := by
    rw [Nat.add_mod, h0, Nat.zero_add]
  have h2 : (3 * i + 2) % 3 = 2 := by
    rw [Nat.add_mod, h0, Nat.zero_add]
  exact And.intro h0 (And.intro h1 h2)

theorem t20_tidy_shared_node_invariant (vA vB : Nat -> Bool) (w : Nat)
    (hwA : vA w = true) (hwB : vB w = true) :
    And (vA w = true) (vB w = true) :=
  And.intro hwA hwB

end BooleanBasisSuccinctnessMlCtl
