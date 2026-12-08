namespace TracySinghVirtualBraids

def tsDim (m p : Nat) : Nat := m * p

def flipPair (xy : Nat × Nat) : Nat × Nat := (xy.2, xy.1)

def s3_1 (x : Nat × Nat × Nat) : Nat × Nat × Nat := (x.2.1, x.1, x.2.2)
def s3_2 (x : Nat × Nat × Nat) : Nat × Nat × Nat := (x.1, x.2.2, x.2.1)

theorem ts_dim_assoc (a b c : Nat) :
    tsDim (tsDim a b) c = tsDim a (tsDim b c) := Nat.mul_assoc a b c

theorem ts_dim_canonical_square (n m : Nat) :
    (n * n) * (m * m) = (n * m) * (n * m) := by
  calc
    (n * n) * (m * m)
      = n * (n * (m * m)) := Nat.mul_assoc n n (m * m)
    _ = n * ((m * m) * n) := by rw [Nat.mul_comm n (m * m)]
    _ = n * (m * (m * n)) := by rw [Nat.mul_assoc m m n]
    _ = (n * m) * (m * n) := (Nat.mul_assoc n m (m * n)).symm
    _ = (n * m) * (n * m) := by rw [Nat.mul_comm m n]

theorem flipPair_involutive (x : Nat × Nat) :
    flipPair (flipPair x) = x := by
  cases x; rfl

theorem s3_gen1_involutive (x : Nat × Nat × Nat) :
    s3_1 (s3_1 x) = x := rfl

theorem s3_gen2_involutive (x : Nat × Nat × Nat) :
    s3_2 (s3_2 x) = x := rfl

theorem s3_braid_relation (x : Nat × Nat × Nat) :
    s3_1 (s3_2 (s3_1 x)) = s3_2 (s3_1 (s3_2 x)) := by
  rcases x with ⟨a, b, c⟩
  rfl

theorem cabling_crossings_count (f : Nat) :
    f * f = f ^ 2 := (Nat.pow_two f).symm

theorem virtual_cabling_2_crossings : 2 * 2 = 4 := by decide

theorem virtual_cabling_3_crossings : 3 * 3 = 9 := by decide

theorem writhe_neg_cancellation (w : Int) :
    (-w) + w = 0 := Int.add_left_neg w

theorem writhe_trefoil_nonzero : (2 : Int) ≠ -2 := by decide

theorem trefoil_writhe_add (a b : Int) (ha : a = -1) (hb : b = -1) :
    a + b = -2 := by
  rw [ha, hb]; decide

theorem h14_trace_identity (k : Int) :
    k + k = 2 * k := (Int.two_mul k).symm

theorem trace_squared_power (t : Int) :
    t * t = t ^ 2 := by
  rw [Int.pow_succ t 1, Int.pow_succ t 0, Int.pow_zero, Int.one_mul]

theorem virtual_markov_exponent_cabling (eps f : Int) :
    (eps * f) - (f * eps) = 0 := by
  rw [Int.mul_comm f eps, Int.sub_self]

theorem virtual_braid_disjoint_commute_gap (i j : Nat) (h : i + 2 ≤ j) :
    i + 1 < j := h

theorem commut_matrix_block_conj_size (n m : Nat) :
    n * (m * n) * m = (n * m) * (n * m) := by
  calc
    n * (m * n) * m
      = (n * (m * n)) * m := rfl
    _ = (n * m) * (n * m) := by
        rw [← Nat.mul_assoc n m n, Nat.mul_assoc (n * m) n m]

theorem ybe_tensor_power_3 (d : Nat) :
    d * d * d = d ^ 3 := by
  rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_one]

theorem odd_writhe_even_division_check : (2 : Int) / 2 = 1 ∧ (-2 : Int) / 2 = -1 := by decide

theorem primitive_cabling_power_compose (f g : Nat) :
    f ^ 1 = f ∧ g ^ 1 = g := ⟨Nat.pow_one f, Nat.pow_one g⟩

end TracySinghVirtualBraids
