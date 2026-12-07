namespace CubicalGeometricCochains

/-- Power of two (`2^k`). -/
def pow2 : Nat -> Nat
  | 0 => 1
  | k + 1 => 2 * pow2 k

/-- Top-dimensional subcube count under dyadic subdivision `sd : K_d(X_n) -> K_d(X_{n+1})`. -/
def sdSubcubes (d : Nat) : Nat := pow2 d

/-- Number of free complementary generators after picking one distinguished subcube `c(G)`. -/
def complementRank (d : Nat) : Nat := pow2 d - 1

/-- Iterated `n`-fold subdivision subcube count `2^(n*d)`. -/
def sdIterCount (n d : Nat) : Nat := pow2 (n * d)

/-- Strict Mayer-Vietoris restriction composite `j_D(i_D(alpha)) = alpha|_{UV} + (-alpha|_{UV})`. -/
def mvJoin (b1 b2 : Int) : Int := b1 + b2

def mvRestrict (alpha : Int) : Int × Int := (alpha, -alpha)

/-- Alternating Euler sum for `I^d` at grid subdivision factor `m`:
    `sum_{k=0}^d (-1)^k * C(d,k) * m^k * (m+1)^(d-k)`. -/
def comb : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => comb n k + comb n (k + 1)

def powNat : Nat -> Nat -> Nat
  | _, 0 => 1
  | a, k + 1 => a * powNat a k

def eulerCubeTerm (d k : Nat) : Int :=
  let sgn : Int := if k % 2 == 0 then 1 else -1
  sgn * Int.ofNat (comb d k * pow2 (d - k))

def eulerCubeAux (d : Nat) : Nat -> Int
  | 0 => eulerCubeTerm d 0
  | k + 1 => eulerCubeAux d k + eulerCubeTerm d (k + 1)

def eulerCube (d : Nat) : Int := eulerCubeAux d d

theorem pow2_zero : pow2 0 = 1 := rfl

theorem pow2_succ (k : Nat) : pow2 (k + 1) = 2 * pow2 k := rfl

theorem pow2_pos (k : Nat) : 0 < pow2 k := by
  induction k with
  | zero => decide
  | succ m ih =>
      change 0 < 2 * pow2 m
      rw [Nat.two_mul]
      exact Nat.lt_of_lt_of_le ih (Nat.le_add_right (pow2 m) (pow2 m))

theorem pow2_add (a b : Nat) : pow2 (a + b) = pow2 a * pow2 b := by
  induction b with
  | zero =>
      change pow2 (a + 0) = pow2 a * 1
      rw [Nat.add_zero, Nat.mul_one]
  | succ k ih =>
      change pow2 (a + (k + 1)) = pow2 a * (2 * pow2 k)
      rw [Nat.add_succ, pow2_succ, ih, Nat.mul_left_comm]

theorem pow2_mul (a b : Nat) : pow2 (a * b) = powNat (pow2 a) b := by
  induction b with
  | zero => rfl
  | succ k ih =>
      change pow2 (a * (k + 1)) = pow2 a * powNat (pow2 a) k
      rw [Nat.mul_succ, pow2_add, ih, Nat.mul_comm]

theorem sdSubcubes_split (d : Nat) :
    sdSubcubes d = 1 + complementRank d := by
  have hp : 1 <= pow2 d := pow2_pos d
  change pow2 d = 1 + (pow2 d - 1)
  rw [Nat.add_comm 1 (pow2 d - 1)]
  exact (Nat.sub_add_cancel hp).symm

theorem sdSubcubes_step (d : Nat) :
    sdSubcubes (d + 1) = 2 * sdSubcubes d := rfl

theorem sdIterCount_zero (d : Nat) : sdIterCount 0 d = 1 := by
  change pow2 (0 * d) = 1
  rw [Nat.zero_mul]
  rfl

theorem sdIterCount_one (d : Nat) : sdIterCount 1 d = sdSubcubes d := by
  change pow2 (1 * d) = pow2 d
  rw [Nat.one_mul]

theorem sdIterCount_succ (n d : Nat) :
    sdIterCount (n + 1) d = sdSubcubes d * sdIterCount n d := by
  change pow2 ((n + 1) * d) = pow2 d * pow2 (n * d)
  rw [Nat.succ_mul, Nat.add_comm (n * d) d, pow2_add]

theorem mv_exact_composite (alpha : Int) :
    let (b1, b2) := mvRestrict alpha
    mvJoin b1 b2 = 0 := by
  change alpha + (-alpha) = 0
  exact Int.add_right_neg alpha

theorem mv_boundary_pair (a1 a2 : Int) :
    mvJoin a1 a2 = mvJoin a2 a1 :=
  Int.add_comm a1 a2

theorem mv_restrict_neg (alpha : Int) :
    mvRestrict (-alpha) = (-alpha, alpha) := by
  change (-alpha, -(-alpha)) = (-alpha, alpha)
  rw [Int.neg_neg]

theorem comb_diag (n : Nat) : comb n n = 1 := by
  induction n with
  | zero => rfl
  | succ k ih =>
      change comb k k + comb k (k + 1) = 1
      rw [ih]
      have hz : forall a b : Nat, a < b -> comb a b = 0 := by
        intro a
        induction a with
        | zero =>
            intro b hb
            cases b with
            | zero => cases hb
            | succ t => rfl
        | succ m ihm =>
            intro b hb
            cases b with
            | zero => cases hb
            | succ t =>
                have hlt1 : m < t := Nat.lt_of_succ_lt_succ hb
                have hlt2 : m < t + 1 := Nat.lt_trans hlt1 (Nat.lt_succ_self t)
                change comb m t + comb m (t + 1) = 0
                rw [ihm t hlt1, ihm (t + 1) hlt2]
      rw [hz k (k + 1) (Nat.lt_succ_self k)]

theorem euler_cube_0 : eulerCube 0 = 1 := by decide
theorem euler_cube_1 : eulerCube 1 = 1 := by decide
theorem euler_cube_2 : eulerCube 2 = 1 := by decide
theorem euler_cube_3 : eulerCube 3 = 1 := by decide
theorem euler_cube_4 : eulerCube 4 = 1 := by decide
theorem euler_cube_5 : eulerCube 5 = 1 := by decide

end CubicalGeometricCochains
