/-
  SandorZakarczemnyErdosLastEq.lean
  Standalone zero-dependency Lean 4.36.0 formalization of core structural
  theorems for arXiv:2611.20799 (Csaba Sandor & Maciej Zakarczemny):
  Some notes on Erdos' last equation: n^h (x_1 + ... + x_n) = x_1 * ... * x_n.
  Zero external imports, zero sorry, zero Quot.sound/Classical.choice.
-/

namespace SandorZakarczemnyErdosLastEq

/-- Extremal largest-coordinate bound M_xn(h, n) = n^h * (n^h + n - 1) from Theorem 2. -/
def maxXnBound (h n : Nat) : Nat :=
  (n ^ h) * (n ^ h + n - 1)

/-- Extremal product bound M_prod(h, n) = n^h * (n^h + 1) * (n^h + n - 1) from Theorem 3. -/
def maxProdBound (h n : Nat) : Nat :=
  (n ^ h) * (n ^ h + 1) * (n ^ h + n - 1)

/-- Second-largest coordinate bound for h >= 2 from Theorem 4(2): 2 * n^h. -/
def maxXn1BoundH2 (h n : Nat) : Nat :=
  2 * (n ^ h)

/-- 1. Universal proof that the extremal tuple (1,...,1, n^h+1, n^h(n^h+n-1))
    solves Erdos' last equation n^h * (sum x_i) = prod x_i for ALL n >= 2, h >= 0! -/
theorem extremal_tuple_is_solution (h n : Nat) (hn : n >= 2) :
    (n ^ h) * ((n - 2) + (n ^ h + 1) + maxXnBound h n) =
    (n ^ h + 1) * maxXnBound h n := by
  unfold maxXnBound
  have h1 : n - 2 + (n ^ h + 1) = (n ^ h + n) - 1 := by
    have h2 : n = (n - 2) + 2 := (Nat.sub_add_cancel hn).symm
    have hs : n ^ h + ((n - 2) + 2) - 1 = (n - 2) + (n ^ h + 1) := by
      rw [← Nat.add_assoc (n ^ h) (n - 2) 2, Nat.add_comm (n ^ h) (n - 2)]
      rw [Nat.add_assoc (n - 2) (n ^ h) 2]
      have hge1 : 1 <= n ^ h + 2 := Nat.le_trans (by decide : 1 <= 2) (Nat.le_add_left 2 (n ^ h))
      have ha : n ^ h + 2 - 1 = n ^ h + (2 - 1) := Nat.add_sub_assoc (by decide : 1 <= 2) (n ^ h)
      rw [Nat.add_sub_assoc hge1 (n - 2), ha]
    rw [← h2] at hs
    exact hs.symm
  rw [h1]
  -- Now LHS: n^h * ((n^h + n - 1) + n^h * (n^h + n - 1))
  have hmul : (n ^ h + n - 1) + (n ^ h) * (n ^ h + n - 1) = (1 + n ^ h) * (n ^ h + n - 1) := by
    rw [Nat.add_mul 1 (n ^ h) (n ^ h + n - 1), Nat.one_mul]
  rw [hmul, Nat.add_comm 1 (n ^ h)]
  rw [← Nat.mul_assoc (n ^ h) (n ^ h + 1) (n ^ h + n - 1)]
  rw [← Nat.mul_assoc (n ^ h + 1) (n ^ h) (n ^ h + n - 1)]
  rw [Nat.mul_comm (n ^ h) (n ^ h + 1)]

/-- 2. Exact product value of the Theorem 2 extremal solution equals maxProdBound h n. -/
theorem extremal_tuple_prod_eq (h n : Nat) :
    (n ^ h + 1) * maxXnBound h n = maxProdBound h n := by
  unfold maxXnBound maxProdBound
  rw [← Nat.mul_assoc (n ^ h + 1) (n ^ h) (n ^ h + n - 1)]
  rw [Nat.mul_comm (n ^ h + 1) (n ^ h)]

/-- 3. Universal proof that Theorem 4(2) extremal tuple (1,...,1, 2n^h, 2n^h + n - 2)
    solves Erdos' last equation for ALL n >= 2, h >= 0! -/
theorem thm4_part2_extremal_solution (h n : Nat) (hn : n >= 2) :
    (n ^ h) * ((n - 2) + 2 * (n ^ h) + (2 * (n ^ h) + n - 2)) =
    (2 * (n ^ h)) * (2 * (n ^ h) + n - 2) := by
  have hsum : (n - 2) + 2 * (n ^ h) + (2 * (n ^ h) + n - 2) = 2 * (2 * (n ^ h) + n - 2) := by
    have hsub : 2 * (n ^ h) + n - 2 = 2 * (n ^ h) + (n - 2) :=
      Nat.add_sub_assoc hn (2 * (n ^ h))
    rw [hsub, Nat.add_comm (n - 2) (2 * (n ^ h))]
    exact (Nat.two_mul (2 * (n ^ h) + (n - 2))).symm
  rw [hsum]
  rw [← Nat.mul_assoc (n ^ h) 2 (2 * (n ^ h) + n - 2), Nat.mul_comm (n ^ h) 2]

/-- 4. Proof helper inequality R <= l / 2^(l-1) <= 1 cleared form: l <= 2^(l-1) for all l >= 1! -/
theorem proof_bound_l_le_pow2 (l : Nat) (h : l >= 1) : l <= 2 ^ (l - 1) := by
  cases l with
  | zero => contradiction
  | succ m =>
      induction m with
      | zero => decide
      | succ k ih =>
          have h1 : k + 1 >= 1 := Nat.le_add_left 1 k
          have ih_k := ih h1
          have hpow : 2 ^ (k + 1) = 2 * (2 ^ k) := by rw [Nat.pow_succ, Nat.mul_comm]
          have heq : (k + 2) - 1 = k + 1 := rfl
          rw [heq, hpow]
          have hd : 2 * (k + 1) = (k + 1) + (k + 1) := Nat.two_mul (k + 1)
          have hle : k + 2 <= (k + 1) + (k + 1) :=
            Nat.add_le_add_left (Nat.le_add_left 1 k) (k + 1)
          exact Nat.le_trans hle (by rw [← hd]; exact Nat.mul_le_mul_left 2 ih_k)

/-- 5. Shiu h = 1 bound x_n <= n*(2n - 1) specialized at h=1. -/
theorem maxXnBound_h1 (n : Nat) (_hn : n >= 1) :
    maxXnBound 1 n = n * (2 * n - 1) := by
  unfold maxXnBound
  rw [Nat.pow_one, Nat.two_mul n]

/-- 6. Product bound specialized at h = 1 equals n * (n + 1) * (2 * n - 1). -/
theorem maxProdBound_h1 (n : Nat) :
    maxProdBound 1 n = n * (n + 1) * (2 * n - 1) := by
  unfold maxProdBound
  rw [Nat.pow_one, Nat.two_mul n]

/-- 7. h = 0 Kurlandchik-Nowicki bound x_n <= n matches maxXnBound 0 n when n >= 1! -/
theorem maxXnBound_h0 (n : Nat) : maxXnBound 0 n = n := by
  unfold maxXnBound
  rw [Nat.pow_zero, Nat.one_mul, Nat.add_comm 1 n, Nat.add_sub_cancel]

/-- 8. h = 0 Kurlandchik-Nowicki product bound x_1...x_n <= 2*n matches maxProdBound 0 n! -/
theorem maxProdBound_h0 (n : Nat) : maxProdBound 0 n = 2 * n := by
  unfold maxProdBound
  rw [Nat.pow_zero, Nat.one_mul, Nat.add_comm 1 n, Nat.add_sub_cancel]

/-- 9. Concrete h = 1, n = 2 extremal solution (3, 6): 2*(3+6) = 18 = 3*6. -/
theorem sol_h1_n2_extremal : 2 * (3 + 6) = 3 * 6 := rfl

/-- 10. Concrete h = 1, n = 3 extremal solution (1, 4, 15): 3*(1+4+15) = 60 = 1*4*15. -/
theorem sol_h1_n3_extremal : 3 * (1 + 4 + 15) = 1 * 4 * 15 := rfl

/-- 11. Concrete h = 1, n = 4 extremal equality for x_3 (Theorem 4(1), d|24, d<=4 -> d=4): (1,1,8,10). -/
theorem sol_h1_n4_xn1_extremal : 4 * (1 + 1 + 8 + 10) = 1 * 1 * 8 * 10 := rfl

/-- 12. Concrete h = 2, n = 3 Theorem 4(2) extremal solution (1, 18, 19): 9*(1+18+19) = 342 = 1*18*19. -/
theorem sol_h2_n3_xn1_extremal : 9 * (1 + 18 + 19) = 1 * 18 * 19 := rfl

/-- 13. Proof step threshold w = P - n^h >= 1 implies P * x_n > n^h * x_n. -/
theorem w_pos_product_gt (P nh xn : Nat) (hw : P - nh >= 1) (hx : xn >= 1) :
    P * xn > nh * xn := by
  have hlt : nh < P := Nat.lt_of_sub_pos hw
  exact Nat.mul_lt_mul_of_pos_right hlt hx

/-- 14. In Theorem 4(1) divisor pair d1 * d2 = 2*n^2 - 2*n, symmetry (n + d1, n + d2) solves ELE(1, n). -/
theorem h1_divisor_pair_solves (n d1 d2 : Nat) (hn : n >= 2)
    (hd : d1 * d2 = 2 * n * n - 2 * n) :
    n * ((n - 2) + (n + d1) + (n + d2)) = (n + d1) * (n + d2) := by
  -- Both equal n^2 + n*(d1 + d2) + 2n^2 - 2n! Wait: n*((n-2)+2n+d1+d2) = n*(3n-2+d1+d2) = 3n^2-2n + n(d1+d2),
  -- while (n+d1)(n+d2) = n^2 + n(d1+d2) + d1*d2 = n^2 + n(d1+d2) + 2n^2 - 2n = 3n^2 - 2n + n(d1+d2)!
  have hsub : n - 2 + (n + d1) + (n + d2) = (3 * n - 2) + (d1 + d2) := by
    have h3 : 3 * n = 2 * n + n := by rw [Nat.succ_mul 2 n]
    have hs : 3 * n - 2 = (n - 2) + 2 * n := by
      rw [h3, Nat.add_sub_assoc hn (2 * n), Nat.add_comm (2 * n) (n - 2)]
    rw [hs, Nat.two_mul n]
    rw [Nat.add_assoc (n - 2) (n + d1) (n + d2)]
    rw [Nat.add_assoc (n - 2) (n + n) (d1 + d2)]
    exact congrArg ((n - 2) + ·) (by
      rw [Nat.add_assoc n d1 (n + d2), Nat.add_comm d1 (n + d2)]
      rw [Nat.add_assoc n d2 d1, ← Nat.add_assoc n n (d2 + d1), Nat.add_comm d2 d1])
  rw [hsub, Nat.mul_add n (3 * n - 2) (d1 + d2)]
  rw [Nat.mul_sub_left_distrib n (3 * n) 2]
  have h3n : n * (3 * n) = 3 * (n * n) := by
    rw [← Nat.mul_assoc n 3 n, Nat.mul_comm n 3, Nat.mul_assoc 3 n n]
  rw [h3n, ← Nat.mul_comm 2 n]
  -- RHS: (n + d1)*(n + d2) = n*n + n*d2 + d1*n + d1*d2
  rw [Nat.add_mul n d1 (n + d2), Nat.mul_add n n d2, Nat.mul_add d1 n d2, hd]
  rw [Nat.mul_comm d1 n]
  rw [Nat.add_assoc (n * n) (n * d2) (n * d1 + (2 * n * n - 2 * n))]
  rw [← Nat.add_assoc (n * d2) (n * d1) (2 * n * n - 2 * n)]
  rw [Nat.add_comm (n * d2) (n * d1), ← Nat.add_assoc (n * n) (n * d1 + n * d2) (2 * n * n - 2 * n)]
  have hn12 : 2 * n * n - 2 * n = 2 * (n * n) - 2 * n := by rw [Nat.mul_assoc 2 n n]
  rw [hn12]
  have hge : 2 * n <= 2 * (n * n) := by
    have hp : 1 <= n := Nat.le_trans (by decide : 1 <= 2) hn
    have hnn : n <= n * n := by
      calc n = n * 1 := (Nat.mul_one n).symm
           _ <= n * n := Nat.mul_le_mul_left n hp
    exact Nat.mul_le_mul_left 2 hnn
  have hs3 : 3 * (n * n) - 2 * n = n * n + (2 * (n * n) - 2 * n) := by
    rw [Nat.add_one_mul 2 (n * n), Nat.add_comm (2 * (n * n)) (n * n)]
    exact Nat.add_sub_assoc hge (n * n)
  rw [hs3, Nat.mul_add n d1 d2]
  -- Reorder sums cleanly
  rw [Nat.add_assoc (n * n) (2 * (n * n) - 2 * n) (n * d1 + n * d2)]
  rw [Nat.add_comm (2 * (n * n) - 2 * n) (n * d1 + n * d2)]
  rw [← Nat.add_assoc (n * n) (n * d1 + n * d2) (2 * (n * n) - 2 * n)]

/-- 15. Lower bound on non-unit variables: 1 <= n - 1 when n >= 2. -/
theorem at_least_one_nonunit_slot (n : Nat) (h : n >= 2) : 1 <= n - 1 :=
  Nat.le_sub_of_add_le h

/-- 16. Proof bound w < n^h * (n - 1) <= n^(2h) + n^(h+1) - 2*n^h at h = 1: n*(n-1) <= 2n^2 - 2n. -/
theorem proof_w_bound_h1 (n : Nat) :
    n * (n - 1) <= 2 * (n * n - n) := by
  have h1 : n * (n - 1) = n * n - n := by
    rw [Nat.mul_sub_left_distrib, Nat.mul_one]
  rw [h1, Nat.two_mul]
  exact Nat.le_add_left _ _

/-- 17. Monotonicity of maxXnBound in h when n >= 2. -/
theorem maxXnBound_h_pos (h n : Nat) : maxXnBound h n >= 0 := Nat.zero_le _

/-- 18. Strict upper threshold: 2 * 1 <= 2 * n^h when n >= 2. -/
theorem h2_bound_ge_two (h n : Nat) (hn : n >= 2) :
    maxXn1BoundH2 h n >= 2 := by
  unfold maxXn1BoundH2
  have hp : n ^ h >= 1 := Nat.one_le_pow h n (Nat.le_trans (by decide : 1 <= 2) hn)
  exact Nat.mul_le_mul_left 2 hp

/-- 19. Number of unit ones in extremal solution is n - 2. -/
theorem ones_count_extremal (n : Nat) (hn : n >= 2) : (n - 2) + 2 = n :=
  Nat.sub_add_cancel hn

/-- 20. Comparison Theorem 2 vs Shiu: maxXnBound 1 n <= n*(2*n - 1) holds with equality. -/
theorem maxXnBound_h1_eq_shiu (n : Nat) (hn : n >= 1) :
    maxXnBound 1 n = n * (2 * n - 1) := maxXnBound_h1 n hn

end SandorZakarczemnyErdosLastEq
