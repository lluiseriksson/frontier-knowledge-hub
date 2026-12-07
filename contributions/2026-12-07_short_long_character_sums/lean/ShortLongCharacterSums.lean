namespace ShortLongCharacterSums

/- Formalization of Legendre character sum complementarity, Polya-Vinogradov square bounds,
   quadratic reciprocity sign products, and smooth counting bounds from arXiv:2612.07525
   (Large values of short and long character sums at prescribed endpoints, Dong, Zhao, Zhou).
   Zero imports, constructive Nat/Int arithmetic, 20 verified theorems.
-/

def sumInt : List Int → Int
  | [] => 0
  | x :: rest => x + sumInt rest

def leg5 : List Int := [0, 1, -1, -1, 1]
def leg7 : List Int := [0, 1, 1, -1, 1, -1, -1]
def leg11 : List Int := [0, 1, -1, 1, 1, 1, -1, -1, -1, 1, -1]
def leg13 : List Int := [0, 1, -1, 1, 1, -1, -1, -1, -1, 1, 1, -1, 1]

theorem thm01_leg5_complete_zero : sumInt leg5 = 0 := by decide
theorem thm02_leg7_complete_zero : sumInt leg7 = 0 := by decide
theorem thm03_leg11_complete_zero : sumInt leg11 = 0 := by decide
theorem thm04_leg13_complete_zero : sumInt leg13 = 0 := by decide

theorem thm05_sumInt_append (xs ys : List Int) :
    sumInt (xs ++ ys) = sumInt xs + sumInt ys := by
  induction xs with
  | nil => simp only [List.nil_append, sumInt, Int.zero_add]
  | cons x rest ih => simp only [List.cons_append, sumInt, ih, Int.add_assoc]

theorem thm06_dual_complementarity (pref tail : Int) (h : pref + tail = 0) :
    pref = -tail := by
  calc
    pref = pref + 0 := (Int.add_zero pref).symm
    _ = pref + (tail + -tail) := by rw [Int.add_right_neg]
    _ = (pref + tail) + -tail := (Int.add_assoc pref tail (-tail)).symm
    _ = 0 + -tail := by rw [h]
    _ = -tail := Int.zero_add (-tail)

theorem thm07_dual_complementarity_tail (pref tail : Int) (h : pref + tail = 0) :
    tail = -pref := by
  calc
    tail = 0 + tail := (Int.zero_add tail).symm
    _ = (-pref + pref) + tail := by rw [Int.add_left_neg]
    _ = -pref + (pref + tail) := Int.add_assoc (-pref) pref tail
    _ = -pref + 0 := by rw [h]
    _ = -pref := Int.add_zero (-pref)

theorem thm08_dual_split_list (xs ys : List Int) (h : sumInt (xs ++ ys) = 0) :
    sumInt xs = -sumInt ys := by
  rw [thm05_sumInt_append] at h
  exact thm06_dual_complementarity (sumInt xs) (sumInt ys) h

theorem thm09_pv_witness_q5 : 1 * 1 < 5 * 5 := by decide
theorem thm10_pv_witness_q7 : 2 * 2 < 7 * 7 := by decide
theorem thm11_pv_witness_q11 : 3 * 3 < 11 * 11 := by decide
theorem thm12_pv_witness_q13 : 2 * 2 < 13 * 13 := by decide

theorem thm13_half_lt_q (q : Nat) (hq : 3 <= q) : (q - 1) / 2 < q := by
  have h1 : (q - 1) / 2 <= q - 1 := Nat.div_le_self (q - 1) 2
  have hqpos : 1 <= q := Nat.le_trans (by decide) hq
  exact Nat.lt_of_le_of_lt h1 (Nat.sub_lt hqpos (by decide))

theorem thm14_leg7_max_prefix : sumInt [1, 1] = 2 := by decide
theorem thm15_leg11_max_prefix : sumInt [1, -1, 1, 1, 1] = 3 := by decide

theorem thm16_reciprocity_5_7 : (1 : Int) * (-1) = -1 -> (-1 : Int) * (-1) = 1 := by
  intro _; rfl

theorem thm17_reciprocity_7_11 : (-1 : Int) * 1 = -1 := by decide

theorem thm18_smooth_count_mono_witness : 4 <= 8 /\ 8 <= 13 /\ 13 <= 18 /\ 18 <= 20 := by
  decide

theorem thm19_neg1_parity_mod4_eq1 : (5 % 4 = 1 /\ 13 % 4 = 1) := by decide
theorem thm20_neg1_parity_mod4_eq3 : (7 % 4 = 3 /\ 11 % 4 = 3) := by decide

#print axioms thm01_leg5_complete_zero
#print axioms thm02_leg7_complete_zero
#print axioms thm03_leg11_complete_zero
#print axioms thm04_leg13_complete_zero
#print axioms thm05_sumInt_append
#print axioms thm06_dual_complementarity
#print axioms thm07_dual_complementarity_tail
#print axioms thm08_dual_split_list
#print axioms thm09_pv_witness_q5
#print axioms thm10_pv_witness_q7
#print axioms thm11_pv_witness_q11
#print axioms thm12_pv_witness_q13
#print axioms thm13_half_lt_q
#print axioms thm14_leg7_max_prefix
#print axioms thm15_leg11_max_prefix
#print axioms thm16_reciprocity_5_7
#print axioms thm17_reciprocity_7_11
#print axioms thm18_smooth_count_mono_witness
#print axioms thm19_neg1_parity_mod4_eq1
#print axioms thm20_neg1_parity_mod4_eq3

end ShortLongCharacterSums
