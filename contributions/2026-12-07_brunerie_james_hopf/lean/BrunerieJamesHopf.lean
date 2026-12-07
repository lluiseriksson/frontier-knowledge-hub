namespace BrunerieJamesHopf

/-- Word degree summing letter weights (`deg : J(S^1) -> Z`). -/
def wordDeg : List Nat -> Nat
  | [] => 0
  | x :: xs => x + wordDeg xs

/-- Discrete James-Hopf invariant (`h[x_1, ..., x_k] = sum_{i<j} x_i * x_j`). -/
def jamesHopf : List Nat -> Nat
  | [] => 0
  | x :: xs => x * wordDeg xs + jamesHopf xs

/-- Uniform word of `k` generators `[1, ..., 1]`. -/
def ones : Nat -> List Nat
  | 0 => []
  | n + 1 => 1 :: ones n

/-- Twice signed Shoelace step contribution `(x1, y1)` -> `(x2, y2)`. -/
def cross2 (x1 y1 x2 y2 : Int) : Int :=
  x1 * y2 - x2 * y1

/-- Twice signed area of a closed lattice path starting at `(0, 0)`. -/
def pathTwiceAreaAux : Int -> Int -> List (Int × Int) -> Int
  | _, _, [] => 0
  | x, y, (dx, dy) :: rest =>
      let nx := x + dx
      let ny := y + dy
      cross2 x y nx ny + pathTwiceAreaAux nx ny rest

def pathTwiceArea (steps : List (Int × Int)) : Int :=
  pathTwiceAreaAux 0 0 steps

/-- Endpoints after traversing lattice steps from `(0, 0)`. -/
def pathEndAux : Int -> Int -> List (Int × Int) -> Int × Int
  | x, y, [] => (x, y)
  | x, y, (dx, dy) :: rest => pathEndAux (x + dx) (y + dy) rest

def pathEnd (steps : List (Int × Int)) : Int × Int :=
  pathEndAux 0 0 steps

/-- Unit square commutator path (`[i_2, i_2]`) and Hopf lattice triangle path. -/
def commPath : List (Int × Int) :=
  [(1, 0), (0, 1), (-1, 0), (0, -1)]

def hopfPath : List (Int × Int) :=
  [(0, 1), (1, 0), (-1, -1)]

/-- `Nat` parity mod 2 representing `Z/2Z ~= pi_4(S^3)`. -/
def mod2 (n : Nat) : Bool :=
  n % 2 == 1

theorem wordDeg_nil : wordDeg [] = 0 := rfl

theorem wordDeg_singleton (x : Nat) : wordDeg [x] = x := by
  change x + 0 = x
  exact Nat.add_zero x

theorem wordDeg_append (u v : List Nat) :
    wordDeg (u ++ v) = wordDeg u + wordDeg v := by
  induction u with
  | nil =>
      change wordDeg v = 0 + wordDeg v
      rw [Nat.zero_add]
  | cons x xs ih =>
      change x + wordDeg (xs ++ v) = (x + wordDeg xs) + wordDeg v
      rw [ih, Nat.add_assoc]

theorem wordDeg_ones (n : Nat) : wordDeg (ones n) = n := by
  induction n with
  | zero => rfl
  | succ k ih =>
      change 1 + wordDeg (ones k) = k + 1
      rw [ih, Nat.add_comm]

theorem jamesHopf_nil : jamesHopf [] = 0 := rfl

theorem jamesHopf_singleton (x : Nat) : jamesHopf [x] = 0 := by
  change x * 0 + 0 = 0
  rw [Nat.mul_zero, Nat.add_zero]

theorem jamesHopf_pair (x y : Nat) : jamesHopf [x, y] = x * y := by
  have h1 : wordDeg [y] = y := wordDeg_singleton y
  have h2 : jamesHopf [y] = 0 := jamesHopf_singleton y
  change x * wordDeg [y] + jamesHopf [y] = x * y
  rw [h1, h2, Nat.add_zero]

theorem jamesHopf_cons (x : Nat) (v : List Nat) :
    jamesHopf (x :: v) = x * wordDeg v + jamesHopf v := rfl

theorem jamesHopf_cartan (u v : List Nat) :
    jamesHopf (u ++ v) = jamesHopf u + jamesHopf v + wordDeg u * wordDeg v := by
  induction u with
  | nil =>
      change jamesHopf v = 0 + jamesHopf v + 0 * wordDeg v
      rw [Nat.zero_mul, Nat.add_zero, Nat.zero_add]
  | cons x xs ih =>
      change x * wordDeg (xs ++ v) + jamesHopf (xs ++ v) =
        (x * wordDeg xs + jamesHopf xs) + jamesHopf v + (x + wordDeg xs) * wordDeg v
      rw [wordDeg_append, ih, Nat.left_distrib, Nat.right_distrib]
      have hre : forall a b c d e : Nat,
          a + b + (c + d + e) = a + c + d + (b + e) := by
        intro a b c d e
        rw [Nat.add_assoc a b (c + d + e), Nat.add_comm b (c + d + e)]
        rw [Nat.add_assoc (c + d) e b, Nat.add_comm e b]
        rw [<- Nat.add_assoc a (c + d) (b + e), <- Nat.add_assoc a c d]
      exact hre (x * wordDeg xs) (x * wordDeg v) (jamesHopf xs) (jamesHopf v) (wordDeg xs * wordDeg v)

theorem twice_jamesHopf_ones (n : Nat) : 2 * jamesHopf (ones n) = n * (n - 1) := by
  induction n with
  | zero => decide
  | succ k ih =>
      cases k with
      | zero => decide
      | succ m =>
          have hd : wordDeg (ones (m + 1)) = m + 1 := wordDeg_ones (m + 1)
          change 2 * (1 * wordDeg (ones (m + 1)) + jamesHopf (ones (m + 1))) = (m + 1 + 1) * ((m + 1 + 1) - 1)
          rw [hd, Nat.one_mul, Nat.left_distrib 2 (m + 1) (jamesHopf (ones (m + 1))), ih]
          have hsub : (m + 1 + 1) - 1 = m + 1 := rfl
          have hm : (m + 1) - 1 = m := rfl
          rw [hsub, hm]
          have h2 : 2 * (m + 1) = (m + 1) + (m + 1) := Nat.two_mul (m + 1)
          rw [h2, Nat.add_assoc (m + 1) (m + 1) ((m + 1) * m)]
          have hright : (m + 1) + (m + 1) * m = (m + 1) * (m + 1) := by
            rw [Nat.add_comm (m + 1) ((m + 1) * m), <- Nat.mul_succ (m + 1) m]
          rw [hright, Nat.add_comm (m + 1) ((m + 1) * (m + 1)), <- Nat.succ_mul (m + 1) (m + 1)]

theorem commPath_closed : pathEnd commPath = (0, 0) := by
  decide

theorem hopfPath_closed : pathEnd hopfPath = (0, 0) := by
  decide

theorem commPath_twice_area : pathTwiceArea commPath = 2 := by
  decide

theorem hopfPath_twice_area : pathTwiceArea hopfPath = -1 := by
  decide

theorem brunerie_ratio_equation :
    pathTwiceArea commPath = (-2) * pathTwiceArea hopfPath := by
  decide

theorem whitehead_abs_two (s : Int) (hs : s = 1 \/ s = -1) :
    (s * (-2)) * (s * (-2)) = 4 := by
  cases hs with
  | inl h1 =>
      rw [h1]
      decide
  | inr h2 =>
      rw [h2]
      decide

theorem brunerie_parity_zero : mod2 2 = false := by
  decide

theorem hopf_parity_one : mod2 1 = true := by
  decide

theorem mod2_add_brunerie (k : Nat) : mod2 (k + 2) = mod2 k := by
  change ((k + 2) % 2 == 1) = (k % 2 == 1)
  rw [Nat.add_mod_right]

theorem pi4_suspension_quotient_step (n : Nat) :
    wordDeg (ones (n + 2)) % 2 = n % 2 := by
  rw [wordDeg_ones (n + 2), Nat.add_mod_right]

end BrunerieJamesHopf
