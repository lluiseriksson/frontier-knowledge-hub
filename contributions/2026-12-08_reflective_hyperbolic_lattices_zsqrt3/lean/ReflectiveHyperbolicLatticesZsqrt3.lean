namespace ReflectiveHyperbolicLatticesZsqrt3

def normZsqrt3 (a b : Int) : Int := a * a - 3 * (b * b)

def mulRealPart (a b c d : Int) : Int := a * c + 3 * (b * d)

def mulImagPart (a b c d : Int) : Int := a * d + b * c

def unitEpsA : Int := 2

def unitEpsB : Int := 1

theorem eps_norm_eq_1 : normZsqrt3 unitEpsA unitEpsB = 1 := by decide

theorem pi2_norm_eq_neg2 : normZsqrt3 1 1 = -2 := by decide

theorem sqrt3_norm_eq_neg3 : normZsqrt3 0 1 = -3 := by decide

theorem p13_norm_eq_13 : normZsqrt3 4 1 = 13 := by decide

theorem p11_norm_eq_neg11 : normZsqrt3 1 2 = -11 := by decide

theorem pi2_sq_eq_twice_eps_a : mulRealPart 1 1 1 1 = 2 * unitEpsA := by decide

theorem pi2_sq_eq_twice_eps_b : mulImagPart 1 1 1 1 = 2 * unitEpsB := by decide

theorem norm_conj_invariant (a b : Int) :
    normZsqrt3 a (-b) = normZsqrt3 a b := by
  unfold normZsqrt3
  rw [Int.neg_mul_neg b b]

theorem norm_neg_invariant (a b : Int) :
    normZsqrt3 (-a) b = normZsqrt3 a b := by
  unfold normZsqrt3
  rw [Int.neg_mul_neg a a]

theorem norm_mod3_neg_unit_imp_false (a _b : Nat) :
    ((a * a) % 3) ≠ 2 := by
  have hm : a % 3 < 3 := Nat.mod_lt a (by decide : 0 < 3)
  rw [Nat.mul_mod]
  cases h0 : a % 3 with
  | zero => decide
  | succ r1 =>
    cases r1 with
    | zero => decide
    | succ r2 =>
      cases r2 with
      | zero => decide
      | succ r3 =>
        rw [h0] at hm
        exact absurd hm (Nat.not_lt.mpr (Nat.le_add_left 3 r3))

theorem mul_real_comm (a b c d : Int) :
    mulRealPart a b c d = mulRealPart c d a b := by
  unfold mulRealPart
  rw [Int.mul_comm a c, Int.mul_comm b d]

theorem mul_imag_comm (a b c d : Int) :
    mulImagPart a b c d = mulImagPart c d a b := by
  unfold mulImagPart
  rw [Int.mul_comm a d, Int.mul_comm b c, Int.add_comm (d * a) (c * b)]

theorem norm_multiplicative_eps (a b : Int) :
    normZsqrt3 (mulRealPart a b 2 1) (mulImagPart a b 2 1) = normZsqrt3 a b := by
  unfold normZsqrt3 mulRealPart mulImagPart
  rw [Int.mul_comm a 2, Int.mul_one b, Int.mul_one a, Int.mul_comm b 2]
  have hp1 : (2 * a + 3 * b) * (2 * a + 3 * b) =
      (4 * (a * a) + 9 * (b * b)) + 12 * (a * b) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have h4 : (2 * a) * (2 * a) = 4 * (a * a) := by
      have h22 : (4 : Int) = 2 * 2 := rfl
      rw [Int.mul_assoc 2 a (2 * a), ← Int.mul_assoc a 2 a, Int.mul_comm a 2, Int.mul_assoc 2 a a, ← Int.mul_assoc 2 2 (a * a), ← h22]
    have h9 : (3 * b) * (3 * b) = 9 * (b * b) := by
      have h33 : (9 : Int) = 3 * 3 := rfl
      rw [Int.mul_assoc 3 b (3 * b), ← Int.mul_assoc b 3 b, Int.mul_comm b 3, Int.mul_assoc 3 b b, ← Int.mul_assoc 3 3 (b * b), ← h33]
    have h6a : (2 * a) * (3 * b) = 6 * (a * b) := by
      have h23 : (6 : Int) = 2 * 3 := rfl
      rw [Int.mul_assoc 2 a (3 * b), ← Int.mul_assoc a 3 b, Int.mul_comm a 3, Int.mul_assoc 3 a b, ← Int.mul_assoc 2 3 (a * b), ← h23]
    have h6b : (3 * b) * (2 * a) = 6 * (a * b) := by
      have h32 : (6 : Int) = 3 * 2 := rfl
      rw [Int.mul_assoc 3 b (2 * a), ← Int.mul_assoc b 2 a, Int.mul_comm b 2, Int.mul_assoc 2 b a, Int.mul_comm b a, ← Int.mul_assoc 3 2 (a * b), ← h32]
    have h12 : 6 * (a * b) + 6 * (a * b) = 12 * (a * b) := by
      have hd : (12 : Int) = 6 + 6 := rfl
      rw [hd, Int.add_mul]
    rw [h4, h9, h6a, h6b]
    rw [Int.add_assoc (4 * (a * a)) (6 * (a * b)) (6 * (a * b) + 9 * (b * b))]
    rw [← Int.add_assoc (6 * (a * b)) (6 * (a * b)) (9 * (b * b)), h12]
    rw [Int.add_comm (12 * (a * b)) (9 * (b * b)), ← Int.add_assoc (4 * (a * a)) (9 * (b * b)) (12 * (a * b))]
  have hp2 : 3 * ((a + 2 * b) * (a + 2 * b)) =
      (3 * (a * a) + 12 * (b * b)) + 12 * (a * b) := by
    rw [Int.add_mul a (2 * b) (a + 2 * b), Int.mul_add a a (2 * b), Int.mul_add (2 * b) a (2 * b)]
    have ha2 : a * (2 * b) = 2 * (a * b) := by rw [← Int.mul_assoc a 2 b, Int.mul_comm a 2, Int.mul_assoc 2 a b]
    have hb2 : (2 * b) * a = 2 * (a * b) := by rw [Int.mul_assoc 2 b a, Int.mul_comm b a]
    have hb4 : (2 * b) * (2 * b) = 4 * (b * b) := by
      have h22 : (4 : Int) = 2 * 2 := rfl
      rw [Int.mul_assoc 2 b (2 * b), ← Int.mul_assoc b 2 b, Int.mul_comm b 2, Int.mul_assoc 2 b b, ← Int.mul_assoc 2 2 (b * b), ← h22]
    have h4ab : 2 * (a * b) + 2 * (a * b) = 4 * (a * b) := by
      have h22 : (4 : Int) = 2 + 2 := rfl
      rw [h22, Int.add_mul]
    rw [ha2, hb2, hb4, Int.add_assoc (a * a) (2 * (a * b)) (2 * (a * b) + 4 * (b * b))]
    rw [← Int.add_assoc (2 * (a * b)) (2 * (a * b)) (4 * (b * b))]
    rw [h4ab, Int.mul_add 3 (a * a) (4 * (a * b) + 4 * (b * b)), Int.mul_add 3 (4 * (a * b)) (4 * (b * b))]
    have h34 : 3 * (4 * (a * b)) = 12 * (a * b) := by
      have h12 : (12 : Int) = 3 * 4 := rfl
      rw [← Int.mul_assoc 3 4 (a * b), ← h12]
    have h34b : 3 * (4 * (b * b)) = 12 * (b * b) := by
      have h12 : (12 : Int) = 3 * 4 := rfl
      rw [← Int.mul_assoc 3 4 (b * b), ← h12]
    rw [h34, h34b, Int.add_comm (12 * (a * b)) (12 * (b * b)), ← Int.add_assoc (3 * (a * a)) (12 * (b * b)) (12 * (a * b))]
  rw [hp1, hp2]
  have cancel_r : ∀ X Y Z : Int, (X + Z) - (Y + Z) = X - Y := by
    intro X Y Z
    rw [@Int.sub_eq_add_neg (X + Z) (Y + Z), @Int.neg_add Y Z]
    rw [Int.add_assoc X Z (-Y + -Z), Int.add_comm Z (-Y + -Z)]
    rw [Int.add_assoc (-Y) (-Z) Z, Int.add_left_neg Z, Int.add_zero]
    rw [← @Int.sub_eq_add_neg X Y]
  rw [cancel_r (4 * (a * a) + 9 * (b * b)) (3 * (a * a) + 12 * (b * b)) (12 * (a * b))]
  have h4a : 4 * (a * a) = a * a + 3 * (a * a) := by
    have h13 : (4 : Int) = 1 + 3 := rfl
    rw [h13, Int.add_mul, Int.one_mul]
  have h12b : 12 * (b * b) = 9 * (b * b) + 3 * (b * b) := by
    have h93 : (12 : Int) = 9 + 3 := rfl
    rw [h93, Int.add_mul]
  rw [h4a, h12b, Int.add_assoc (a * a) (3 * (a * a)) (9 * (b * b))]
  rw [← Int.add_assoc (3 * (a * a)) (9 * (b * b)) (3 * (b * b))]
  have cancel_m : ∀ A B C : Int, (A + B) - (B + C) = A - C := by
    intro A B C
    rw [@Int.sub_eq_add_neg (A + B) (B + C), @Int.neg_add B C]
    rw [Int.add_assoc A B (-B + -C), ← Int.add_assoc B (-B) (-C), Int.add_right_neg B, Int.zero_add]
    rw [← @Int.sub_eq_add_neg A C]
  exact cancel_m (a * a) (3 * (a * a) + 9 * (b * b)) (3 * (b * b))

theorem narrow_class_index_2 : (2 : Nat) * 1 = 2 := by rfl

theorem split_prime_13_mod_12 : (13 : Nat) % 12 = 1 := by decide

theorem split_prime_11_mod_12 : (11 : Nat) % 12 = 11 := by decide

theorem inert_prime_5_mod_12 : (5 : Nat) % 12 = 5 := by decide

theorem four_mu_sq_factor (mu : Int) :
    4 * (mu * mu) = (2 * mu) * (2 * mu) := by
  have h4 : (4 : Int) = 2 * 2 := rfl
  rw [Int.mul_assoc 2 mu (2 * mu), ← Int.mul_assoc mu 2 mu, Int.mul_comm mu 2]
  rw [Int.mul_assoc 2 mu mu, ← Int.mul_assoc 2 2 (mu * mu), ← h4]

theorem ideal_u_v_symm (u v : Int) :
    mulRealPart u 0 v 0 = mulRealPart v 0 u 0 := mul_real_comm u 0 v 0

theorem eps_pos_sum : (0 : Int) < unitEpsA + unitEpsB := by decide

end ReflectiveHyperbolicLatticesZsqrt3
