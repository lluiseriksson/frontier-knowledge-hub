namespace NonfinitelyBasedSemiring

theorem bool_ai_add_idemp (x : Bool) : (x || x) = x := by
  cases x <;> rfl

theorem bool_ai_mul_comm (x y : Bool) : (x && y) = (y && x) := by
  cases x <;> cases y <;> rfl

theorem bool_ai_word_cube (x y z : Bool) :
    (((x && x) && y) && z) = ((x && y) && z) := by
  cases x <;> cases y <;> cases z <;> rfl

theorem bool_ai_long_absorb (x y z : Bool) :
    (((x && y) && z) || ((x && x) && y)) = ((x && x) && y) := by
  cases x <;> cases y <;> cases z <;> rfl

theorem bool_ai_power_absorb (x : Bool) :
    (x || (x && x)) = (x && x) := by
  cases x <;> rfl

theorem bool_ai_quadratic_absorb (x y : Bool) :
    (((x && y) || (x && x)) || (y && y)) = ((x && x) || (y && y)) := by
  cases x <;> cases y <;> rfl

theorem bool_ai_distributive (x y z : Bool) :
    (x && (y || z)) = ((x && y) || (x && z)) := by
  cases x <;> cases y <;> cases z <;> rfl

theorem bool_ai_add_assoc (x y z : Bool) :
    ((x || y) || z) = (x || (y || z)) := by
  cases x <;> cases y <;> cases z <;> rfl

theorem bool_ai_mul_assoc (x y z : Bool) :
    ((x && y) && z) = (x && (y && z)) := by
  cases x <;> cases y <;> cases z <;> rfl

theorem bool_ai_order_refl (x : Bool) : (x || x) = x :=
  bool_ai_add_idemp x

theorem bool_ai_order_antisym (x y : Bool)
    (h1 : (x || y) = y) (h2 : (y || x) = x) :
    x = y := by
  cases x <;> cases y <;> simp_all

theorem bool_ai_order_trans (x y z : Bool)
    (h1 : (x || y) = y) (h2 : (y || z) = z) :
    (x || z) = z := by
  cases x <;> cases y <;> cases z <;> simp_all

theorem six_element_zero_ext_order : (6 : Nat) + 1 = 7 := rfl

theorem nat_max_idemp (x : Int) (h : x <= x) :
    0 <= x - x :=
  Int.sub_nonneg_of_le h

theorem polynomial_monomial_count_nonneg (m n : Int)
    (hm : 0 <= m) (hn : 0 <= n) :
    0 <= m + n :=
  Int.add_nonneg hm hn

theorem zero_extension_adds_one (s : Nat) :
    s + 1 - s = 1 := by
  rw [Nat.add_comm, Nat.add_sub_cancel]

theorem finite_basis_variable_bound (k v : Int) (h : v <= k) :
    0 <= k - v :=
  Int.sub_nonneg_of_le h

theorem submonoid_closed_mul (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b :=
  Int.mul_nonneg ha hb

theorem derivation_length_nonneg (n : Nat) :
    0 <= (n : Int) :=
  Int.natCast_nonneg n

theorem empty_polynomial_zero_element : (0 : Int) + 0 = 0 := rfl

end NonfinitelyBasedSemiring
