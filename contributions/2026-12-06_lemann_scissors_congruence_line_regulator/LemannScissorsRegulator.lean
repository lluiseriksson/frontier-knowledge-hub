namespace LemannScissorsRegulator

/-- 2x2 determinant on rational/integer rotation generators for K_1 volume regulator. -/
def det2 (a b c d : Int) : Int := a * d - b * c

/-- Interval total circumference from partition [Phi_0, ..., Phi_n]. -/
def len2 (p0 p1 : Int) : Int := p0 + p1
def len3 (p0 p1 p2 : Int) : Int := p0 + p1 + p2

/-- Bar complex differential of [a | b] in B_2(Z). -/
def barDiff2 (a b : Int) : Int := a - (a + b) + b

theorem t01_det2_antisym (a b c d : Int) :
    det2 c d a b = - det2 a b c d := by
  dsimp only [det2]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  rw [Int.mul_comm c b, Int.mul_comm d a, Int.add_comm]

theorem t02_det2_diag_zero (a b : Int) :
    det2 a b a b = 0 := by
  dsimp only [det2]
  rw [Int.mul_comm b a, Int.sub_self]

theorem t03_det2_col_add (a b c d k : Int) :
    det2 a (b + k * a) c (d + k * c) = det2 a b c d := by
  dsimp only [det2]
  rw [Int.mul_add a d (k * c), Int.add_mul b (k * a) c]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have hk1 : a * (k * c) = a * c * k := by rw [Int.mul_comm k c, ← Int.mul_assoc]
  have hk2 : k * a * c = a * c * k := by
    rw [Int.mul_comm k a, Int.mul_assoc a k c, Int.mul_comm k c, ← Int.mul_assoc]
  rw [hk1, hk2]
  have swap4 : ∀ x y z w : Int, (x + y) + (z + w) = (x + z) + (y + w) := fun x y z w => by
    rw [Int.add_assoc, ← Int.add_assoc y z w, Int.add_comm y z, Int.add_assoc z y w, ← Int.add_assoc]
  rw [swap4 (a * d) (a * c * k) (-(b * c)) (-(a * c * k)), Int.add_right_neg, Int.add_zero]

theorem t04_det2_scale_row1 (k a b c d : Int) :
    det2 (k * a) (k * b) c d = k * det2 a b c d := by
  dsimp only [det2]
  rw [Int.mul_sub, Int.mul_assoc, Int.mul_assoc]

theorem t05_det2_scale_row2 (k a b c d : Int) :
    det2 a b (k * c) (k * d) = k * det2 a b c d := by
  dsimp only [det2]
  rw [Int.mul_sub]
  rw [Int.mul_comm a (k * d), Int.mul_assoc k d a, Int.mul_comm d a]
  rw [Int.mul_comm b (k * c), Int.mul_assoc k c b, Int.mul_comm c b]

theorem t06_bar_diff2_vanish (a b : Int) : barDiff2 a b = 0 := by
  dsimp only [barDiff2]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc a (-a + -b) b, Int.add_assoc (-a) (-b) b, Int.add_left_neg, Int.add_zero, Int.add_right_neg]

theorem t07_torus2_cycle_zero (a b : Int) :
    barDiff2 a b - barDiff2 b a = 0 := by
  rw [t06_bar_diff2_vanish a b, t06_bar_diff2_vanish b a, Int.sub_self]

/-- Rotation angle composition on circle [0, L) commutes. -/
theorem t08_iet_rotation_comm (a b x : Int) :
    (x + a) + b = (x + b) + a := by
  rw [Int.add_assoc, Int.add_comm a b, ← Int.add_assoc]

theorem t09_iet_rotation_assoc (a b c x : Int) :
    ((x + a) + b) + c = x + (a + b + c) := by
  rw [Int.add_assoc, Int.add_assoc, ← Int.add_assoc a b c]

/-- Scissors congruence length additivity invariant K_0. -/
theorem t10_scissors_k0_length_add (a b c d : Int) (hab : a = c) (hcd : b = d) :
    len2 a b = len2 c d := by
  rw [hab, hcd]

theorem t11_scissors_k0_three_piece (a b c : Int) :
    len3 a b c = len3 c b a := by
  dsimp only [len3]
  rw [Int.add_assoc, Int.add_comm a (b + c), Int.add_comm b c]

theorem t12_iet_cut_rejoin (L a : Int) : a + (L - a) = L := by
  rw [Int.sub_eq_add_neg, Int.add_comm L (-a), ← Int.add_assoc, Int.add_right_neg, Int.zero_add]

theorem t13_kn_degree_shift (n : Nat) : n + 1 > 0 := Nat.succ_pos n
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

theorem t14_k0_ext1_match : binom 4 1 = 4 := rfl
theorem t15_k1_ext2_match : binom 4 2 = 6 := rfl
theorem t16_k2_ext3_match : binom 4 3 = 4 := rfl
theorem t17_k3_ext4_match : binom 4 4 = 1 := rfl
theorem t18_binom_exterior_sum_4 : 1 + 4 + 6 + 4 + 1 = 16 := rfl

/-- Regulator multiplicative scaling across degree-2 spans. -/
theorem t19_regulator_norm_identity (u v : Int) :
    det2 u v 0 1 = u := by
  dsimp only [det2]
  rw [Int.mul_one, Int.mul_zero, Int.sub_zero]

/-- Skew-symmetry of 1D regulator wedge pairing <Phi_0, Phi_1>. -/
theorem t20_wedge_antisym_sum (x y : Int) :
    det2 x y 1 1 + det2 y x 1 1 = 0 := by
  dsimp only [det2]
  simp only [Int.mul_one, Int.sub_eq_add_neg]
  rw [← Int.add_assoc (x + -y) y (-x), Int.add_assoc x (-y) y, Int.add_left_neg, Int.add_zero, Int.add_right_neg]

end LemannScissorsRegulator
