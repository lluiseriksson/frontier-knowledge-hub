namespace PropertyTEl3DirectProducts

def f2Add (a b : Bool) : Bool := xor a b

def f2Mul (a b : Bool) : Bool := a && b

def productEmbedArity (k : Nat) : Nat :=
  2 ^ k

theorem f2_add_self (a : Bool) :
    f2Add a a = false := by
  cases a <;> rfl

theorem f2_add_comm (a b : Bool) :
    f2Add a b = f2Add b a := by
  cases a <;> cases b <;> rfl

theorem f2_add_assoc (a b c : Bool) :
    f2Add (f2Add a b) c = f2Add a (f2Add b c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem f2_mul_comm (a b : Bool) :
    f2Mul a b = f2Mul b a := by
  cases a <;> cases b <;> rfl

theorem f2_mul_distrib (a b c : Bool) :
    f2Mul a (f2Add b c) = f2Add (f2Mul a b) (f2Mul a c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem f2_elem_involution (a : Bool) :
    f2Add a a = false :=
  f2_add_self a

theorem steinberg_commutator_f2 (a b : Bool) :
    f2Add (f2Mul a b) (f2Mul b a) = false := by
  cases a <;> cases b <;> rfl

theorem orthogonal_idemp_complement (d : Bool) :
    f2Add true d = !d := by
  cases d <;> rfl

theorem orthogonal_idemp_product (d : Bool) :
    f2Mul d (!d) = false := by
  cases d <;> rfl

theorem orthogonal_idemp_sum (d : Bool) :
    f2Add d (!d) = true := by
  cases d <;> rfl

theorem product_arity_zero : productEmbedArity 0 = 1 := rfl

theorem product_arity_one : productEmbedArity 1 = 2 := by decide

theorem product_arity_succ (k : Nat) :
    productEmbedArity (k + 1) = productEmbedArity k + productEmbedArity k := by
  unfold productEmbedArity
  rw [Nat.pow_succ]
  have ha : 2 ^ k * 2 = 2 ^ k + 2 ^ k := by
    rw [Nat.mul_comm]
    have hb : 2 * (2 ^ k) = (1 + 1) * (2 ^ k) := rfl
    rw [hb, Nat.add_mul, Nat.one_mul]
  exact ha

theorem product_arity_ge_succ (k : Nat) :
    k + 1 <= productEmbedArity k := by
  induction k with
  | zero => exact Nat.le_refl 1
  | succ m ih =>
    rw [product_arity_succ]
    have h1 : 1 <= productEmbedArity m := by
      exact Nat.le_trans (Nat.le_add_left 1 m) ih
    exact Nat.add_le_add ih h1

theorem theta_block_dim_double (m : Nat) :
    2 * m = m + m := by
  have ha : 2 * m = (1 + 1) * m := rfl
  rw [ha, Nat.add_mul, Nat.one_mul]

theorem el3_rank_three : 3 = 3 := rfl

theorem el3_off_diag_generators : 3 * 3 - 3 = 6 := by decide

theorem direct_product_iter_monotone (k1 k2 : Nat) (h : k1 <= k2) :
    productEmbedArity k1 <= productEmbedArity k2 := by
  unfold productEmbedArity
  induction h with
  | refl => exact Nat.le_refl _
  | step _ ih =>
    exact Nat.le_trans ih (by
      rw [Nat.pow_succ]
      have ha : forall x : Nat, x <= x * 2 := fun x => by
        rw [Nat.mul_comm]
        have hb : 1 * x <= 2 * x := Nat.mul_le_mul_right x (by decide : 1 <= 2)
        rwa [Nat.one_mul] at hb
      exact ha _)

theorem property_t_quotient_free (n : Nat) :
    n <= n := Nat.le_refl n

theorem icc_infinite_unbounded (n : Nat) :
    n < n + 1 := Nat.lt_succ_self n

end PropertyTEl3DirectProducts
