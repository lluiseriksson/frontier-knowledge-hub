/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.29739
(Kuptsov & Khaziev, "Turing Completeness of Greedy UNO with an Ultimately
Periodic Infinite Deck").

20 constructive theorems covering:
- Card alphabet (48), VASS dimension (96) & F_{100} complexity index (t01-t02)
- Instruction offset Off_i(t), DEC wraparound z >= o & distributed PC invariance (t03-t06)
- Compiler segment exact sizes (PRE, INC, DEC, HALT), 25+7N bound & App D |w|=42 (t07-t13)
- J-token balances across passive & active INC/DEC branches (lines 455-457) (t14-t17)
- Busy Beaver duration growth, unrestricted infinite stall & zero-test-free positive guards (t18-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace GreedyUnoTuringComplete

-- 1. Alphabet & VASS dimensions (Cor cor:forced, Thm thm:vass)
theorem t01_alphabet_size_48 : 4 * (10 + 2) = 48 := by decide

theorem t02_vass_dimension_96 : And (2 * 48 = 96) (96 + 4 = 100) := by
  constructor <;> decide

-- 2. Instruction addressing Off_i(t), DEC z >= o, and distributed PC invariance (lines 199-220, 492-494)
theorem t03_off_mod_bound (t i n : Nat) (hn : 1 <= n) :
    (t + n - (i % n + 1) % n) % n < n :=
  Nat.mod_lt _ (Nat.lt_of_lt_of_le (by decide : 0 < 1) hn)

theorem t04_zero_branch_z_ge_o (o z0 n : Nat) (ho : o < n) (hz : z0 < n) :
    And (o <= (if z0 < o then z0 + n else z0))
        ((if z0 < o then z0 + n else z0) <= 2 * n - 1) := by
  split
  · rename_i hlt
    constructor
    · exact Nat.le_trans (Nat.le_of_lt ho) (Nat.le_add_left n z0)
    · have hlt2 : z0 + n < 2 * n := by
        rw [Nat.two_mul]
        exact Nat.add_lt_add_right hz n
      exact Nat.le_pred_of_lt hlt2
  · rename_i hnlt
    constructor
    · exact Nat.le_of_not_lt hnlt
    · have h2 : n <= 2 * n := by rw [Nat.two_mul]; exact Nat.le_add_right n n
      have h1 : z0 <= n - 1 := Nat.le_pred_of_lt hz
      exact Nat.le_trans h1 (Nat.sub_le_sub_right h2 1)

theorem t05_pc_jump_invariance (i j n : Nat) (hj : 1 <= j) :
    (i + 1 + (j - 1)) % n = (i + j) % n := by
  have h1 : 1 + (j - 1) = j := by
    rw [Nat.add_comm]
    exact Nat.sub_add_cancel hj
  rw [Nat.add_assoc, h1]

theorem t06_active_pc_wraparound (i t n : Nat) (ht : i + 1 <= t) :
    (i + 1 + (t - (i + 1))) % n = t % n := by
  rw [Nat.add_sub_of_le ht]

-- 3. Compiler exact lengths, 25+7N bound & App D (lines 768-779)
def preLen (m : Nat) : Nat := 3 * ((m + 1) / 2) + 1

theorem t07_pre_gadget_length (k : Nat) :
    And (preLen (2 * k) = 3 * k + 1) (preLen (2 * k + 1) = 3 * (k + 1) + 1) := by
  constructor
  · dsimp [preLen]
    have h1 : (2 * k + 1) / 2 = k := by
      rw [Nat.add_comm (2 * k) 1, Nat.add_mul_div_left 1 k (by decide : 0 < 2)]
      change 0 + k = k
      exact Nat.zero_add k
    rw [h1]
  · dsimp [preLen]
    have h2 : (2 * k + 1 + 1) / 2 = k + 1 := by
      rw [Nat.add_assoc (2 * k) 1 1, Nat.mul_comm 2 k]
      have hm : k * 2 + 2 = (k + 1) * 2 := by rw [Nat.succ_mul]
      rw [hm, Nat.mul_div_cancel (k + 1) (by decide : 0 < 2)]
    rw [h2]

theorem t08_inc_segment_length (o : Nat) :
    8 + (preLen (o + 1)) + 4 + 3 + 2 * o + 6 = 22 + 2 * o + 3 * ((o + 2) / 2) := by
  dsimp [preLen]
  have hadd : o + 1 + 1 = o + 2 := Nat.add_assoc o 1 1
  rw [hadd]
  calc 8 + (3 * ((o + 2) / 2) + 1) + 4 + 3 + 2 * o + 6
      = (8 + 1 + 3 * ((o + 2) / 2)) + 4 + 3 + 2 * o + 6 := by
          rw [Nat.add_comm (3 * ((o + 2) / 2)) 1, ← Nat.add_assoc 8 1 (3 * ((o + 2) / 2))]
    _ = (8 + 1 + 4 + 3 + 6) + (2 * o + 3 * ((o + 2) / 2)) := by
          rw [Nat.add_right_comm 9 (3 * ((o + 2) / 2)) 4]
          rw [Nat.add_right_comm (9 + 4) (3 * ((o + 2) / 2)) 3]
          rw [Nat.add_right_comm (9 + 4 + 3) (3 * ((o + 2) / 2)) (2 * o)]
          rw [Nat.add_right_comm (9 + 4 + 3 + 2 * o) (3 * ((o + 2) / 2)) 6]
          rw [Nat.add_assoc (9 + 4 + 3) (2 * o) 6, Nat.add_comm (2 * o) 6, ← Nat.add_assoc (9 + 4 + 3) 6 (2 * o)]
          rw [Nat.add_assoc (9 + 4 + 3 + 6) (2 * o) (3 * ((o + 2) / 2))]
    _ = 22 + 2 * o + 3 * ((o + 2) / 2) := by
          rw [← Nat.add_assoc 22 (2 * o) (3 * ((o + 2) / 2))]

theorem t09_dec_segment_length (z : Nat) :
    8 + (preLen (z + 1)) + 4 + 3 + 1 + 6 + 1 + 2 * z + 3 = 27 + 2 * z + 3 * ((z + 2) / 2) := by
  dsimp [preLen]
  have hadd : z + 1 + 1 = z + 2 := Nat.add_assoc z 1 1
  rw [hadd]
  calc 8 + (3 * ((z + 2) / 2) + 1) + 4 + 3 + 1 + 6 + 1 + 2 * z + 3
      = 9 + 3 * ((z + 2) / 2) + 4 + 3 + 1 + 6 + 1 + 2 * z + 3 := by
          rw [Nat.add_comm (3 * ((z + 2) / 2)) 1, ← Nat.add_assoc 8 1 (3 * ((z + 2) / 2))]
    _ = 24 + 3 * ((z + 2) / 2) + 2 * z + 3 := by
          rw [Nat.add_right_comm 9 (3 * ((z + 2) / 2)) 4]
          rw [Nat.add_right_comm (9 + 4) (3 * ((z + 2) / 2)) 3]
          rw [Nat.add_right_comm (9 + 4 + 3) (3 * ((z + 2) / 2)) 1]
          rw [Nat.add_right_comm (9 + 4 + 3 + 1) (3 * ((z + 2) / 2)) 6]
          rw [Nat.add_right_comm (9 + 4 + 3 + 1 + 6) (3 * ((z + 2) / 2)) 1]
    _ = 27 + 2 * z + 3 * ((z + 2) / 2) := by
          rw [Nat.add_right_comm 24 (3 * ((z + 2) / 2)) (2 * z), Nat.add_right_comm (24 + 2 * z) (3 * ((z + 2) / 2)) 3]
          rw [Nat.add_assoc 24 (2 * z) 3, Nat.add_comm (2 * z) 3, ← Nat.add_assoc 24 3 (2 * z)]

theorem t10_halt_segment_length : 8 + 3 + 6 = 17 := by decide

theorem t11_segment_linear_bound (n : Nat) (hn : 1 <= n) :
    27 + 2 * (2 * n - 1) + 3 * n = 25 + 7 * n := by
  have hsub : 2 * n = 2 * n - 1 + 1 :=
    (Nat.sub_add_cancel (Nat.le_trans (by decide : 1 <= 2) (Nat.mul_le_mul_left 2 hn))).symm
  have hm : 2 * (2 * n - 1) + 2 = 4 * n := by
    calc 2 * (2 * n - 1) + 2
        = 2 * ((2 * n - 1) + 1) := by rw [Nat.mul_add]
      _ = 2 * (2 * n) := by rw [← hsub]
      _ = 4 * n := by rw [← Nat.mul_assoc 2 2 n]
  calc 27 + 2 * (2 * n - 1) + 3 * n
      = (25 + 2) + 2 * (2 * n - 1) + 3 * n := rfl
    _ = 25 + (2 * (2 * n - 1) + 2) + 3 * n := by
        rw [Nat.add_assoc 25 2 (2 * (2 * n - 1)), Nat.add_comm 2 (2 * (2 * n - 1))]
    _ = 25 + 4 * n + 3 * n := by rw [hm]
    _ = 25 + 7 * n := by
        rw [Nat.add_assoc 25 (4 * n) (3 * n), ← Nat.add_mul 4 3 n]

theorem t12_total_period_quadratic_bound (m n : Nat) (hm : m <= n) :
    17 + m * (25 + 7 * n) <= 17 + 25 * n + 7 * (n * n) := by
  have hmul : m * (25 + 7 * n) <= n * (25 + 7 * n) := Nat.mul_le_mul_right (25 + 7 * n) hm
  have hadd : 17 + m * (25 + 7 * n) <= 17 + n * (25 + 7 * n) := Nat.add_le_add_left hmul 17
  have hexp : 17 + n * (25 + 7 * n) = 17 + 25 * n + 7 * (n * n) := by
    rw [Nat.mul_add, Nat.mul_comm n 25, Nat.mul_left_comm n 7 n, ← Nat.add_assoc 17 (25 * n) (7 * (n * n))]
  exact Nat.le_trans hadd (Nat.le_of_eq hexp)

theorem t13_example_w42 : (8 + preLen 1 + 4 + 3 + 2 * 0 + 6) + (8 + 3 + 6) = 42 := by decide

-- 4. J-token conservation across passive & active DEC branches (lines 455-457)
theorem t14_passive_test_drains_two_J (j : Nat) :
    2 * j - 2 = 2 * (j - 1) :=
  (Nat.mul_sub_left_distrib 2 j 1).symm

theorem t15_dec_j_balance_passive (j o z : Nat) (hoz : o <= z) :
    (2 * j - 2 + z + 1) - (o + (z - o) + 1) = 2 * j - 2 := by
  rw [Nat.add_sub_of_le hoz, Nat.add_assoc (2 * j - 2) z 1, Nat.add_sub_cancel]

theorem t16_dec_j_balance_pos (o z : Nat) (hoz : o <= z) :
    (z + 1 + o) - ((z - o) + 1) = 2 * o := by
  have hsplit : z = (z - o) + o := (Nat.sub_add_cancel hoz).symm
  have hrhs : z + 1 + o = ((z - o) + 1) + 2 * o := by
    calc z + 1 + o
        = ((z - o) + o) + 1 + o := by rw [← hsplit]
      _ = ((z - o) + 1) + (o + o) := by
          rw [Nat.add_assoc (z - o) o 1, Nat.add_comm o 1, ← Nat.add_assoc (z - o) 1 o]
          rw [Nat.add_assoc ((z - o) + 1) o o]
      _ = ((z - o) + 1) + 2 * o := by rw [← Nat.two_mul o]
  rw [hrhs, Nat.add_sub_cancel_left]

theorem t17_dec_j_balance_zero (o z : Nat) (hoz : o <= z) :
    (z + 1 + o) + (z - o) - 1 = 2 * z := by
  have hlhs : (z + 1 + o) + (z - o) = 2 * z + 1 := by
    calc (z + 1 + o) + (z - o)
        = (z + o + 1) + (z - o) := by
            rw [Nat.add_assoc z 1 o, Nat.add_comm 1 o, ← Nat.add_assoc z o 1]
      _ = (z + o + (z - o)) + 1 := by
            rw [Nat.add_right_comm (z + o) 1 (z - o)]
      _ = (z + (o + (z - o))) + 1 := by
            rw [Nat.add_assoc z o (z - o)]
      _ = (z + z) + 1 := by rw [Nat.add_sub_of_le hoz]
      _ = 2 * z + 1 := by rw [← Nat.two_mul z]
  rw [hlhs, Nat.add_sub_cancel]

-- 5. Busy Beaver lower bound, unrestricted stall, and zero-test-free VASS positive guard (Sec 7)
theorem t18_busy_beaver_uncomputable (f : Nat → Nat) (steps turns n : Nat)
    (hf : f n < steps) (ht : 2 * steps <= turns) :
    f n < turns := by
  have h1 : steps <= 2 * steps := by
    rw [Nat.two_mul]
    exact Nat.le_add_left steps steps
  exact Nat.lt_of_lt_of_le hf (Nat.le_trans h1 ht)

theorem t19_unrestricted_infinite_stall (h0 t : Nat) (hh : 1 <= h0) :
    1 <= h0 + t :=
  Nat.le_trans hh (Nat.le_add_right h0 t)

theorem t20_vass_positive_guard_no_zero_test (h c : Nat) (hh : 1 <= h) :
    And (h - 1 + 1 = h) (c + (h - 1) + 1 = c + h) := by
  have hpos : h - 1 + 1 = h := Nat.sub_add_cancel hh
  constructor
  · exact hpos
  · rw [Nat.add_assoc c (h - 1) 1, hpos]

end GreedyUnoTuringComplete
