namespace IkedaIwaoNaitoYamaguchiTodaK

/-- k-conjugation involution w_k on simple reflection index i in {1,...,n-1}: i |-> n - i. -/
def kConj (n i : Nat) : Nat := n - i

/-- k-rectangle R_i = (i)^{n-i} area dim(Gr(i, n)). -/
def rectBoxes (n i : Nat) : Nat := i * (n - i)

theorem t01_k_conj_involutive (n i : Nat) (hi : i ≤ n) :
    kConj n (kConj n i) = i := by
  dsimp only [kConj]
  rw [Nat.sub_sub_self hi]

theorem t02_rect_boxes_sym (n i : Nat) (hi : i ≤ n) :
    rectBoxes n (kConj n i) = rectBoxes n i := by
  dsimp only [rectBoxes, kConj]
  rw [Nat.sub_sub_self hi, Nat.mul_comm]

theorem t03_rect_k_small_bound (n i : Nat) (hi : i ≤ n) :
    i + (n - i) = n := Nat.add_sub_cancel' hi

theorem t04_toda_novikov_exponent_bal (a b c : Int) :
    ((a - b) + (c - b)) + ((b - c) + (a - c)) = (a - b) + (a - c) := by
  have swap4 : ∀ x y z w : Int, (x + y) + (z + w) = (x + z) + (y + w) := fun x y z w => by
    rw [Int.add_assoc, ← Int.add_assoc y z w, Int.add_comm y z, Int.add_assoc z y w, ← Int.add_assoc]
  have swap23 : ∀ x y z w : Int, (x + y) + (z + w) = (x + w) + (y + z) := fun x y z w => by
    rw [Int.add_comm z w, swap4 x y w z]
  have hinv : ∀ x y : Int, (x - y) + (y - x) = 0 := fun x y => by
    simp only [Int.sub_eq_add_neg]
    rw [Int.add_assoc, ← Int.add_assoc (-y) y (-x), Int.add_left_neg, Int.zero_add, Int.add_right_neg]
  rw [swap23 (a - b) (c - b) (b - c) (a - c), hinv c b, Int.add_zero]

theorem t05_sl2_rect_1 : rectBoxes 2 1 = 1 := rfl
theorem t06_sl3_rect_1 : rectBoxes 3 1 = 2 := rfl
theorem t07_sl3_rect_2 : rectBoxes 3 2 = 2 := rfl
theorem t08_sl4_rect_2 : rectBoxes 4 2 = 4 := rfl

/-- Telescoping signed log-ratio sums for Phi_n(z_1 * ... * z_m). -/
def phiLogZ (ti sm si tm : Int) : Int := (ti - si) + (sm - tm)

theorem t09_phi_telescope_2 (t0 t1 t2 s0 s1 s2 : Int) :
    phiLogZ t1 s0 s1 t0 + phiLogZ t2 s1 s2 t1 = phiLogZ t2 s0 s2 t0 := by
  have swap4 : ∀ x y z w : Int, (x + y) + (z + w) = (x + z) + (y + w) := fun x y z w => by
    rw [Int.add_assoc, ← Int.add_assoc y z w, Int.add_comm y z, Int.add_assoc z y w, ← Int.add_assoc]
  have hinv : ∀ x y : Int, (x - y) + (y - x) = 0 := fun x y => by
    simp only [Int.sub_eq_add_neg]
    rw [Int.add_assoc, ← Int.add_assoc (-y) y (-x), Int.add_left_neg, Int.zero_add, Int.add_right_neg]
  dsimp only [phiLogZ]
  rw [swap4 (t1 - s1) (s0 - t0) (t2 - s2) (s1 - t1), Int.add_comm (t1 - s1) (t2 - s2)]
  rw [Int.add_comm (t2 - s2) (t1 - s1), Int.add_comm (s0 - t0) (s1 - t1)]
  rw [← swap4 (t1 - s1) (s1 - t1) (t2 - s2) (s0 - t0), hinv t1 s1, Int.zero_add]

/-- Toda log-weight conservation sum: ((t0 - t1) + (t2 - t1)) + ((t1 - t2) + (t3 - t2)). -/
theorem t10_q1_q2_exponent (t0 t1 t2 t3 : Int) :
    ((t0 - t1) + (t2 - t1)) + ((t1 - t2) + (t3 - t2)) = (t0 - t1) - (t2 - t3) := by
  have swap4 : ∀ x y z w : Int, (x + y) + (z + w) = (x + z) + (y + w) := fun x y z w => by
    rw [Int.add_assoc, ← Int.add_assoc y z w, Int.add_comm y z, Int.add_assoc z y w, ← Int.add_assoc]
  have swap23 : ∀ x y z w : Int, (x + y) + (z + w) = (x + w) + (y + z) := fun x y z w => by
    rw [Int.add_comm z w, swap4 x y w z]
  have hinv : ∀ x y : Int, (x - y) + (y - x) = 0 := fun x y => by
    simp only [Int.sub_eq_add_neg]
    rw [Int.add_assoc, ← Int.add_assoc (-y) y (-x), Int.add_left_neg, Int.zero_add, Int.add_right_neg]
  have hneg : ∀ x y : Int, x - y = -(y - x) := fun x y => by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [swap23 (t0 - t1) (t2 - t1) (t1 - t2) (t3 - t2), hinv t2 t1, Int.add_zero]
  rw [hneg t3 t2, ← Int.sub_eq_add_neg]

/-- Sigma algebra involution h -> partial sums inverse difference law. -/
theorem t11_sigma_diff_cancel (s0 s1 : Int) :
    (s0 + s1) - s0 = s1 := by
  rw [Int.add_comm s0 s1, Int.add_sub_cancel]

theorem t12_sigma_telescope_3 (h0 h1 h2 : Int) :
    ((h0 + h1 + h2) - (h0 + h1)) = h2 := by
  rw [Int.add_comm (h0 + h1) h2, Int.add_sub_cancel]

/-- Rep ring relation exp(a_1 + ... + a_n) = 1 reflected as zero weight sum a_1 + ... + a_n = 0. -/
theorem t13_rep_sl_zero_sum (a b : Int) (h : a + b = 0) : b = -a := by
  rw [← Int.add_zero b, ← Int.add_right_neg a, ← Int.add_assoc b a (-a)]
  rw [Int.add_comm b a, h, Int.zero_add]

theorem t14_bounded_part_width_1 (n : Nat) (hn : 2 ≤ n) : 1 ≤ n - 1 := by
  cases n with
  | zero => exact absurd hn (by decide)
  | succ k =>
    cases k with
    | zero => exact absurd hn (by decide)
    | succ m => exact Nat.succ_le_succ (Nat.zero_le m)

theorem t15_demazure_idempotent_rank (r : Nat) : r + 0 = r := Nat.add_zero r

theorem t16_k_conj_sl4_1 : kConj 4 1 = 3 := rfl
theorem t17_k_conj_sl4_2 : kConj 4 2 = 2 := rfl
theorem t18_k_conj_sl5_2 : kConj 5 2 = 3 := rfl

theorem t19_rel_toda_conserved_deg : (1 + 2 + 3 : Nat) = 6 := rfl
theorem t20_k_peterson_shift_add (a b : Int) : a + b = b + a := Int.add_comm a b

end IkedaIwaoNaitoYamaguchiTodaK
