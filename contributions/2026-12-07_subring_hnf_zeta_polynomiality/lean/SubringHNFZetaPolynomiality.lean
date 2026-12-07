namespace SubringHNFZetaPolynomiality

/-- Composition check for HNF diagonal exponents `(a_1, ..., a_{n-1})` summing to `e`. -/
def listSum : List Nat -> Nat
  | [] => 0
  | x :: xs => x + listSum xs

def allPos : List Nat -> Bool
  | [] => true
  | x :: xs => Nat.ble 1 x && allPos xs

/-- HNF `Z^2` subring identity + Hadamard closure predicate for `col0 = (pa, 0)`, `col1 = (u, pb)`. -/
def isZ2HNFSubring (pa pb u : Nat) : Bool :=
  (pb == 1) && (u < pa) && ((1 + pa - (u % pa)) % pa == 0) &&
    ((u * u + pa - ((pb * u) % pa)) % pa == 0)

/-- Irreducibility modulo `p`: all coordinates congruent mod `p`. -/
def isZ2Irred (p pa pb u : Nat) : Bool :=
  (pa % p == 0) && ((u + p - (pb % p)) % p == 0)

/-- Standard unobstructed composition `alpha_0 = [3,3,2,2,2,2,1,1,1]` (`thm:main`). -/
def alphaZero : List Nat := [3, 3, 2, 2, 2, 2, 1, 1, 1]

/-- Number of subrings of `Z^3` at index `p^2`: `3 * p + 1`. -/
def f3Square (p : Nat) : Nat := 3 * p + 1

/-- Liu's irreducible index decomposition base `f_1(p^0) = 1`. -/
def f1Count (e : Nat) : Nat := if e == 0 then 1 else 0

theorem alphaZero_len : alphaZero.length = 9 := by decide
theorem alphaZero_sum : listSum alphaZero = 17 := by decide
theorem alphaZero_pos : allPos alphaZero = true := by decide

theorem listSum_append (u v : List Nat) :
    listSum (u ++ v) = listSum u + listSum v := by
  induction u with
  | nil =>
      change listSum v = 0 + listSum v
      rw [Nat.zero_add]
  | cons x xs ih =>
      change x + listSum (xs ++ v) = (x + listSum xs) + listSum v
      rw [ih, Nat.add_assoc]

theorem listSum_singleton (x : Nat) : listSum [x] = x := by
  change x + 0 = x
  exact Nat.add_zero x

theorem allPos_append (u v : List Nat) :
    allPos (u ++ v) = (allPos u && allPos v) := by
  induction u with
  | nil =>
      change allPos v = (true && allPos v)
      rfl
  | cons x xs ih =>
      change (Nat.ble 1 x && allPos (xs ++ v)) = ((Nat.ble 1 x && allPos xs) && allPos v)
      rw [ih]
      cases Nat.ble 1 x with
      | false => rfl
      | true => rfl

theorem f1Count_zero : f1Count 0 = 1 := rfl
theorem f1Count_succ (k : Nat) : f1Count (k + 1) = 0 := rfl

theorem f3Square_p2 : f3Square 2 = 7 := by decide
theorem f3Square_p3 : f3Square 3 = 10 := by decide
theorem f3Square_p5 : f3Square 5 = 16 := by decide

theorem f3Square_step (p : Nat) : f3Square (p + 1) = f3Square p + 3 := by
  change 3 * (p + 1) + 1 = (3 * p + 1) + 3
  rw [Nat.left_distrib 3 p 1, Nat.mul_one, Nat.add_assoc (3 * p) 3 1, Nat.add_comm 3 1]

theorem z2_canonical_subring_p2_e1 : isZ2HNFSubring 2 1 1 = true := by decide
theorem z2_canonical_subring_p3_e2 : isZ2HNFSubring 9 1 1 = true := by decide
theorem z2_nonunit_pb_fails : isZ2HNFSubring 2 2 1 = false := by decide

theorem z2_irred_p2_e1 : isZ2Irred 2 2 1 1 = true := by decide
theorem z2_irred_p5_e2 : isZ2Irred 5 25 1 1 = true := by decide
theorem z2_split_e0_not_irred : isZ2Irred 2 1 1 0 = false := by decide

theorem diag_prod_index_add (a b : Nat) (p : Nat) :
    (p ^ a) * (p ^ b) = p ^ (a + b) := by
  induction b with
  | zero =>
      rw [Nat.add_zero, Nat.pow_zero, Nat.mul_one]
  | succ k ih =>
      rw [Nat.add_succ]
      change p ^ a * (p ^ k * p) = p ^ (a + k) * p
      rw [<- Nat.mul_assoc (p ^ a) (p ^ k) p, ih]

theorem hnf_10_dim_minus_1 : 10 - 1 = 9 := rfl

end SubringHNFZetaPolynomiality
