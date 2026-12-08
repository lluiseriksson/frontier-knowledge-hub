namespace MonotonePolynomialTimeHierarchy

def diamondLen (n : Nat) : Nat := 2 * n

def diamondWeight (n : Nat) : Nat := n

def sigmaSize (n p q : Nat) : Nat := n + p + q

def bitDual (b : Nat) : Nat := 1 - b

theorem diamond_len_double (n : Nat) : diamondLen n = n + n := by
  unfold diamondLen
  exact Nat.two_mul n

theorem diamond_weight_half_len (n : Nat) :
    2 * diamondWeight n = diamondLen n := by
  unfold diamondWeight diamondLen
  rfl

theorem diamond_antichain_gap (n : Nat) (h : 1 ≤ n) :
    diamondWeight n < diamondLen n := by
  unfold diamondWeight diamondLen
  rw [Nat.two_mul n]
  exact Nat.lt_add_of_pos_left h

theorem bit_dual_zero : bitDual 0 = 1 := by rfl

theorem bit_dual_one : bitDual 1 = 0 := by rfl

theorem bit_dual_involution (b : Nat) (hb : b ≤ 1) :
    bitDual (bitDual b) = b := by
  unfold bitDual
  exact Nat.sub_sub_self hb

theorem bit_dual_antitone (a b : Nat) (h : a ≤ b) :
    bitDual b ≤ bitDual a := by
  unfold bitDual
  exact Nat.sub_le_sub_left h 1

theorem chi_leq_clause_11 : Nat.max (bitDual 1) 1 = 1 := by rfl

theorem chi_leq_clause_00 : Nat.max (bitDual 0) 0 = 1 := by rfl

theorem chi_leq_clause_01 : Nat.max (bitDual 0) 1 = 1 := by rfl

theorem chi_leq_clause_10 : Nat.max (bitDual 1) 0 = 0 := by rfl

theorem chi_not_leq_pair_10 : Nat.min 1 (bitDual 0) = 1 := by rfl

theorem chi_not_leq_pair_11 : Nat.min 1 (bitDual 1) = 0 := by rfl

theorem exists_posP_top_collapse (x0 x1 m : Nat) (hx : x0 ≤ x1) :
    x0 + m ≤ x1 + m := Nat.add_le_add_right hx m

theorem sigma_alt_witness_len (n p : Nat) :
    diamondLen (n + p) = diamondLen n + diamondLen p := by
  unfold diamondLen
  exact Nat.mul_add 2 n p

theorem sigma_size_mono_witness (n p q : Nat) :
    n ≤ sigmaSize n p q := by
  unfold sigmaSize
  rw [Nat.add_assoc]
  exact Nat.le_add_right n (p + q)

theorem mph_alternation_step (k : Nat) : k < k + 1 := Nat.lt_succ_self k

theorem diamond_pair_bound (n p q : Nat) :
    sigmaSize n p q < diamondLen (sigmaSize n p q) + 1 := by
  unfold diamondLen
  rw [Nat.two_mul]
  exact Nat.lt_of_le_of_lt (Nat.le_add_right _ _) (Nat.lt_succ_self _)

theorem posATM_dual_weight_sum (n p : Nat) :
    diamondWeight n + diamondWeight p = diamondWeight (n + p) := rfl

theorem coNP_dual_flip_sum (w : Nat) :
    w + (diamondLen w - w) = diamondLen w := by
  unfold diamondLen
  rw [Nat.two_mul w, Nat.add_sub_cancel]

end MonotonePolynomialTimeHierarchy
