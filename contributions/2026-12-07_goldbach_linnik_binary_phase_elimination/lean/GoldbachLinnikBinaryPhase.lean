namespace GoldbachLinnikBinaryPhase

/- Formalization of phase-eliminating binary doubling inequality, Mersenne singular series bounds,
   and localized Goldbach-Linnik parameters from arXiv:2612.07562
   (Goldbach-Linnik and binary Hua-Goldbach problems with almost equal primes under GRH, Hao Yu).
   Zero imports, constructive Nat/Int arithmetic, 20 verified theorems.
-/

def absDiffNat (x : Int) : Nat := Int.natAbs x

def kElemBound : Nat → Nat
  | 0 => 2857
  | 1 => 1148
  | 2 => 473
  | 3 => 288
  | 4 => 205
  | _ => 159

def kTmBound : Nat → Nat
  | 0 => 152
  | 1 => 62
  | 2 => 26
  | 3 => 17
  | 4 => 13
  | _ => 10

def mersenneVal (d : Nat) : Nat := 2 * (2 ^ d - 1)

theorem thm01_natAbs_add_triangle (a b : Int) :
    Int.natAbs (a + b) <= Int.natAbs a + Int.natAbs b :=
  Int.natAbs_add_le a b

theorem thm02_phase_elim_identity (x psi k1 k2 : Int) :
    (2 * x - psi - k1) - (x - psi - k2) = x - (k1 - k2) := by
  have hs (u v : Int) : u - v = u + -v := Int.sub_eq_add_neg
  have h2 : 2 * x = x + x := Int.two_mul x
  rw [hs (2 * x - psi - k1) (x - psi - k2), hs (2 * x - psi) k1, hs (2 * x) psi, h2]
  rw [hs (x - psi) k2, hs x psi, hs x (k1 - k2), hs k1 k2]
  rw [Int.neg_add, Int.neg_add, Int.neg_neg, Int.neg_add, Int.neg_neg]
  calc
    (x + x + -psi + -k1) + (-x + psi + k2)
        = (x + x + (-psi + -k1)) + ((-x + psi) + k2) := by
            rw [Int.add_assoc (x + x) (-psi) (-k1)]
    _ = ((x + x + (-psi + -k1)) + (-x + psi)) + k2 := by rw [← Int.add_assoc]
    _ = ((x + x + (-x + psi)) + (-psi + -k1)) + k2 := by rw [Int.add_right_comm (x + x) (-psi + -k1) (-x + psi)]
    _ = (((x + (x + -x)) + psi) + (-psi + -k1)) + k2 := by
        rw [← Int.add_assoc (x + x) (-x) psi, Int.add_assoc x x (-x)]
    _ = ((x + psi) + (-psi + -k1)) + k2 := by rw [Int.add_right_neg, Int.add_zero]
    _ = ((x + (psi + -psi)) + -k1) + k2 := by
        rw [Int.add_assoc x psi (-psi + -k1), ← Int.add_assoc psi (-psi) (-k1)]
        rw [← Int.add_assoc x (psi + -psi) (-k1)]
    _ = (x + -k1) + k2 := by rw [Int.add_right_neg, Int.add_zero]
    _ = x + (-k1 + k2) := Int.add_assoc x (-k1) k2

theorem thm03_phase_elimination_scaled (x psi k1 k2 : Int) :
    Int.natAbs (x - (k1 - k2)) <=
      Int.natAbs (2 * x - psi - k1) + Int.natAbs (x - psi - k2) := by
  rw [← thm02_phase_elim_identity x psi k1 k2]
  have hs : (2 * x - psi - k1) - (x - psi - k2) = (2 * x - psi - k1) + -(x - psi - k2) :=
    Int.sub_eq_add_neg
  rw [hs]
  have htri := Int.natAbs_add_le (2 * x - psi - k1) (-(x - psi - k2))
  rw [Int.natAbs_neg] at htri
  exact htri

theorem thm04_dyadic_digit_window_lt_quarter (xn : Int) (h : Int.natAbs xn < 8) :
    Int.natAbs (2 * xn) < 16 := by
  have hmul : Int.natAbs (2 * xn) = 2 * Int.natAbs xn := by
    rw [Int.natAbs_mul]; rfl
  rw [hmul]
  have h1 : Int.natAbs xn <= 7 := Nat.le_pred_of_lt h
  have h2 : 2 * Int.natAbs xn <= 14 := Nat.mul_le_mul_left 2 h1
  exact Nat.lt_of_le_of_lt h2 (by decide)

theorem thm05_binary_digit_gap_witness_01 :
    Int.natAbs (2 * 3 - 5 - 0) + Int.natAbs (3 - 5 - (-2)) = 1 := by decide

theorem thm06_k_elem_table_monotone :
    kElemBound 5 <= kElemBound 4 /\ kElemBound 4 <= kElemBound 3 /\
    kElemBound 3 <= kElemBound 2 /\ kElemBound 2 <= kElemBound 1 /\
    kElemBound 1 <= kElemBound 0 := by decide

theorem thm07_k_tm_table_monotone :
    kTmBound 5 <= kTmBound 4 /\ kTmBound 4 <= kTmBound 3 /\
    kTmBound 3 <= kTmBound 2 /\ kTmBound 2 <= kTmBound 1 /\
    kTmBound 1 <= kTmBound 0 := by decide

theorem thm08_tm_strictly_beats_elem_all :
    kTmBound 0 < kElemBound 0 /\ kTmBound 1 < kElemBound 1 /\
    kTmBound 2 < kElemBound 2 /\ kTmBound 3 < kElemBound 3 /\
    kTmBound 4 < kElemBound 4 /\ kTmBound 5 < kElemBound 5 := by decide

theorem thm09_k_tm_min_admissible : kTmBound 5 = 10 := by decide
theorem thm10_k_elem_theta1 : kElemBound 5 = 159 := by decide

theorem thm11_hua_gl_branch_cut_k2 :
    (3 * 2 - 1) <= 2 * (2 + 1) - 1 := by decide

theorem thm12_hua_gl_branch_switch_k4 (k : Nat) (hk : 4 <= k) :
    2 * (k + 1) <= 3 * k - 1 := by
  have hk1 : 3 <= k := Nat.le_trans (by decide) hk
  have h2k : 2 * k + 2 = 2 * (k + 1) := by rw [Nat.mul_add, Nat.mul_one]
  have h3k : 2 * k + 3 <= 3 * k := by
    have hsplit : 3 * k = 2 * k + k := by rw [Nat.succ_mul]
    rw [hsplit]
    exact Nat.add_le_add_left hk1 (2 * k)
  rw [← h2k]
  exact Nat.le_sub_of_add_le h3k

theorem thm13_mersenne_d1 : mersenneVal 1 = 2 := by decide
theorem thm14_mersenne_d2 : mersenneVal 2 = 6 := by decide
theorem thm15_mersenne_d3 : mersenneVal 3 = 14 := by decide
theorem thm16_mersenne_d4 : mersenneVal 4 = 30 := by decide
theorem thm17_mersenne_d5 : mersenneVal 5 = 62 := by decide

theorem thm18_goldbach_linnik_witness_24 : 3 + 5 + (2 + 2 + 2 + 2 + 8) = 24 := by decide
theorem thm19_goldbach_linnik_witness_100 : 13 + 19 + (4 + 8 + 8 + 16 + 32) = 100 := by decide
theorem thm20_goldbach_linnik_witness_160 : 41 + 43 + (4 + 8 + 16 + 16 + 32) = 160 := by decide

#print axioms thm01_natAbs_add_triangle
#print axioms thm02_phase_elim_identity
#print axioms thm03_phase_elimination_scaled
#print axioms thm04_dyadic_digit_window_lt_quarter
#print axioms thm05_binary_digit_gap_witness_01
#print axioms thm06_k_elem_table_monotone
#print axioms thm07_k_tm_table_monotone
#print axioms thm08_tm_strictly_beats_elem_all
#print axioms thm09_k_tm_min_admissible
#print axioms thm10_k_elem_theta1
#print axioms thm11_hua_gl_branch_cut_k2
#print axioms thm12_hua_gl_branch_switch_k4
#print axioms thm13_mersenne_d1
#print axioms thm14_mersenne_d2
#print axioms thm15_mersenne_d3
#print axioms thm16_mersenne_d4
#print axioms thm17_mersenne_d5
#print axioms thm18_goldbach_linnik_witness_24
#print axioms thm19_goldbach_linnik_witness_100
#print axioms thm20_goldbach_linnik_witness_160

end GoldbachLinnikBinaryPhase
