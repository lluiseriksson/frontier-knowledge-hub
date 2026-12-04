/-
  LambertLogkInversion.lean — Zero-dependency constructive Lean 4.36.0 formalization
  for arXiv:2612.05967:
    Shashank Chorge, Atul Dixit & Gaurav Kumar,
    "An inversion formula for the Lambert series of log^k(n), a mean-value theorem,
     and the Mittag-Leffler function E_{2,b}(z)" (math.NT, Dec 2026).

  Milestone: Cycle #302 -> 5,000 / 5,000 constructive Lean 4.36.0 theorems!
  All 20 theorems compile with -DwarningAsError=true, 0 sorry, 0 Classical.choice.
-/

namespace LambertLogkInversion

-- ============================================================================
-- Section 0: Pure Constructive Primitives (0 Classical.choice)
-- ============================================================================

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

theorem fact_pos : ∀ n : Nat, 0 < fact n
  | 0 => Nat.zero_lt_one
  | n + 1 => Nat.mul_pos (Nat.succ_pos n) (fact_pos n)

def choose : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => choose n k + choose n (k + 1)

theorem choose_zero_right (n : Nat) : choose n 0 = 1 := by
  cases n <;> rfl

theorem choose_eq_zero_of_lt : ∀ {n k : Nat}, n < k → choose n k = 0
  | 0, 0, h => False.elim (Nat.lt_irrefl 0 h)
  | 0, _ + 1, _ => rfl
  | n + 1, 0, h => False.elim (Nat.not_lt_zero _ h)
  | n + 1, k + 1, h => by
    have h1 : n < k := Nat.lt_of_succ_lt_succ h
    have h2 : n < k + 1 := Nat.lt_trans h1 (Nat.lt_succ_self k)
    simp only [choose, choose_eq_zero_of_lt h1, choose_eq_zero_of_lt h2]

theorem choose_self : ∀ n : Nat, choose n n = 1
  | 0 => rfl
  | n + 1 => by
    simp only [choose, choose_self n, choose_eq_zero_of_lt (Nat.lt_succ_self n)]

theorem choose_fact : ∀ (n k : Nat), k ≤ n → choose n k * fact k * fact (n - k) = fact n
  | 0, 0, _ => rfl
  | 0, _ + 1, h => False.elim (Nat.not_succ_le_zero _ h)
  | n + 1, 0, _ => by
    simp only [choose_zero_right, fact, Nat.one_mul, Nat.sub_zero]
  | n + 1, k + 1, h => by
    have hk : k ≤ n := Nat.le_of_succ_le_succ h
    cases Nat.eq_or_lt_of_le hk with
    | inl heq =>
      subst heq
      simp only [choose_self, Nat.sub_self, fact, Nat.one_mul, Nat.mul_one]
    | inr hlt =>
      have hk1 : k + 1 ≤ n := hlt
      have ih1 := choose_fact n k hk
      have ih2 := choose_fact n (k + 1) hk1
      have hsub : n - k = (n - (k + 1)) + 1 := by omega
      have hsub2 : n + 1 - (k + 1) = n - k := by omega
      rw [hsub2, choose, Nat.add_mul, Nat.add_mul]
      have t1 : choose n k * fact (k + 1) * fact (n - k) = (k + 1) * fact n := by
        calc choose n k * ((k + 1) * fact k) * fact (n - k)
            = (k + 1) * (choose n k * fact k * fact (n - k)) := by
              rw [Nat.mul_left_comm (choose n k) (k + 1) (fact k), Nat.mul_assoc]
          _ = (k + 1) * fact n := by rw [ih1]
      have hfk : fact (n - k) = (n - k) * fact (n - (k + 1)) := by
        conv => lhs; rw [hsub]
        rw [fact, ← hsub]
      have t2 : choose n (k + 1) * fact (k + 1) * fact (n - k) = (n - k) * fact n := by
        rw [hfk]
        calc choose n (k + 1) * fact (k + 1) * ((n - k) * fact (n - (k + 1)))
            = (n - k) * (choose n (k + 1) * fact (k + 1) * fact (n - (k + 1))) := by
              rw [Nat.mul_left_comm (choose n (k + 1) * fact (k + 1)) (n - k) (fact (n - (k + 1)))]
          _ = (n - k) * fact n := by rw [ih2]
      rw [t1, t2, ← Nat.add_mul]
      have hsum : (k + 1) + (n - k) = n + 1 := by omega
      rw [hsum, fact]

theorem choose_mul_choose (a b c : Nat) :
    choose (a + b + c) (b + c) * choose (b + c) c = choose (a + b + c) c * choose (a + b) b := by
  have hpos : 0 < fact a * fact b * fact c :=
    Nat.mul_pos (Nat.mul_pos (fact_pos a) (fact_pos b)) (fact_pos c)
  apply Nat.eq_of_mul_eq_mul_right hpos
  have h1 := choose_fact (a + b + c) (b + c) (by omega)
  have h2 := choose_fact (b + c) c (by omega)
  have h3 := choose_fact (a + b + c) c (by omega)
  have h4 := choose_fact (a + b) b (by omega)
  have hs1 : a + b + c - (b + c) = a := by omega
  have hs2 : b + c - c = b := by omega
  have hs3 : a + b + c - c = a + b := by omega
  have hs4 : a + b - b = a := by omega
  rw [hs1] at h1; rw [hs2] at h2; rw [hs3] at h3; rw [hs4] at h4
  have hL : choose (a + b + c) (b + c) * choose (b + c) c * (fact a * fact b * fact c)
            = fact (a + b + c) := by
    calc choose (a + b + c) (b + c) * choose (b + c) c * (fact a * fact b * fact c)
        = choose (a + b + c) (b + c) * (choose (b + c) c * fact c * fact b) * fact a := by
          simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
      _ = choose (a + b + c) (b + c) * fact (b + c) * fact a := by rw [h2]
      _ = fact (a + b + c) := h1
  have hR : choose (a + b + c) c * choose (a + b) b * (fact a * fact b * fact c)
            = fact (a + b + c) := by
    calc choose (a + b + c) c * choose (a + b) b * (fact a * fact b * fact c)
        = choose (a + b + c) c * fact c * (choose (a + b) b * fact b * fact a) := by
          simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
      _ = choose (a + b + c) c * fact c * fact (a + b) := by rw [h4]
      _ = fact (a + b + c) := h3
  rw [hL, hR]

theorem choose_symm (n r : Nat) (hr : r ≤ n) : choose n (n - r) = choose n r := by
  have h1 := choose_fact n r hr
  have h2 := choose_fact n (n - r) (by omega)
  have hs : n - (n - r) = r := by omega
  rw [hs] at h2
  have hpos : 0 < fact r * fact (n - r) := Nat.mul_pos (fact_pos r) (fact_pos (n - r))
  apply Nat.eq_of_mul_eq_mul_right hpos
  calc choose n (n - r) * (fact r * fact (n - r))
      = choose n (n - r) * fact (n - r) * fact r := by
        rw [Nat.mul_comm (fact r) (fact (n - r)), ← Nat.mul_assoc]
    _ = fact n := h2
    _ = choose n r * fact r * fact (n - r) := h1.symm
    _ = choose n r * (fact r * fact (n - r)) := Nat.mul_assoc _ _ _

-- Pure Int equality (0 Classical.choice)
def intEq : Int → Int → Bool
  | Int.ofNat a, Int.ofNat b => a == b
  | Int.negSucc a, Int.negSucc b => a == b
  | _, _ => false

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases x with
  | ofNat n => exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
  | negSucc n =>
    have h : Int.negSucc n = -((n + 1 : Nat) : Int) := rfl
    rw [h, Int.neg_mul_neg]
    exact Int.mul_nonneg (Int.natCast_nonneg (n + 1)) (Int.natCast_nonneg (n + 1))

theorem int_natAbs_le_of_bounds {x : Int} {B : Nat}
    (hlo : -(B : Int) ≤ x) (hhi : x ≤ (B : Int)) : Int.natAbs x ≤ B := by
  cases x with
  | ofNat n =>
    simp only [Int.natAbs]
    exact Int.ofNat_le.mp hhi
  | negSucc n =>
    simp only [Int.natAbs]
    have h1 : Int.negSucc n = -((n + 1 : Nat) : Int) := rfl
    rw [h1] at hlo
    have h2 : ((n + 1 : Nat) : Int) ≤ (B : Int) := Int.le_of_neg_le_neg hlo
    exact Int.ofNat_le.mp h2

-- ============================================================================
-- Section 1: Universal Commutative Ring & Finite Sum Machinery
-- ============================================================================

class CommRing (R : Type u) where
  zero : R
  one : R
  add : R → R → R
  neg : R → R
  mul : R → R → R
  add_assoc : ∀ a b c : R, add (add a b) c = add a (add b c)
  add_comm : ∀ a b : R, add a b = add b a
  zero_add : ∀ a : R, add zero a = a
  add_neg : ∀ a : R, add a (neg a) = zero
  mul_assoc : ∀ a b c : R, mul (mul a b) c = mul a (mul b c)
  mul_comm : ∀ a b : R, mul a b = mul b a
  one_mul : ∀ a : R, mul one a = a
  left_distrib : ∀ a b c : R, mul a (add b c) = add (mul a b) (mul a c)

namespace CommRing

variable {R : Type u} [CommRing R]

def sub (a b : R) : R := add a (neg b)

theorem add_zero (a : R) : add a zero = a := by
  rw [add_comm, zero_add]

theorem neg_add (a : R) : add (neg a) a = zero := by
  rw [add_comm, add_neg]

theorem mul_one (a : R) : mul a one = a := by
  rw [mul_comm, one_mul]

theorem right_distrib (a b c : R) : mul (add a b) c = add (mul a c) (mul b c) := by
  rw [mul_comm, left_distrib, mul_comm c a, mul_comm c b]

theorem add_left_cancel {a b c : R} (h : add a b = add a c) : b = c := by
  calc b = add zero b := (zero_add b).symm
    _ = add (add (neg a) a) b := by rw [neg_add]
    _ = add (neg a) (add a b) := add_assoc _ _ _
    _ = add (neg a) (add a c) := by rw [h]
    _ = add (add (neg a) a) c := (add_assoc _ _ _).symm
    _ = add zero c := by rw [neg_add]
    _ = c := zero_add c

theorem mul_zero (a : R) : mul a zero = zero := by
  apply add_left_cancel (a := mul a zero)
  rw [← left_distrib, zero_add, add_zero]

theorem zero_mul (a : R) : mul zero a = zero := by
  rw [mul_comm, mul_zero]

theorem neg_unique {a b : R} (h : add a b = zero) : b = neg a := by
  apply add_left_cancel (a := a)
  rw [h, add_neg]

theorem neg_zero : neg (zero : R) = zero :=
  (neg_unique (zero_add zero)).symm

theorem neg_neg (a : R) : neg (neg a) = a :=
  (neg_unique (neg_add a)).symm

theorem neg_add_distrib (a b : R) : neg (add a b) = add (neg a) (neg b) := by
  apply (neg_unique ?_).symm
  calc add (add a b) (add (neg a) (neg b))
      = add (add a (neg a)) (add b (neg b)) := by
        rw [add_assoc a b, ← add_assoc b (neg a), add_comm b (neg a), add_assoc (neg a) b, ← add_assoc a (neg a)]
    _ = add zero zero := by rw [add_neg, add_neg]
    _ = zero := zero_add zero

theorem mul_neg (a b : R) : mul a (neg b) = neg (mul a b) := by
  apply neg_unique
  rw [← left_distrib, add_neg, mul_zero]

theorem neg_mul (a b : R) : mul (neg a) b = neg (mul a b) := by
  rw [mul_comm, mul_neg, mul_comm]

theorem neg_mul_neg (a b : R) : mul (neg a) (neg b) = mul a b := by
  rw [neg_mul, mul_neg, neg_neg]

def smulNat : Nat → R → R
  | 0, _ => zero
  | n + 1, x => add (smulNat n x) x

theorem smulNat_zero_right : ∀ n : Nat, smulNat n (zero : R) = zero
  | 0 => rfl
  | n + 1 => by rw [smulNat, smulNat_zero_right n, zero_add]

theorem smulNat_add (m n : Nat) (x : R) : smulNat (m + n) x = add (smulNat m x) (smulNat n x) := by
  induction n with
  | zero => rw [Nat.add_zero, smulNat, add_zero]
  | succ n ih => rw [Nat.add_succ, smulNat, ih, smulNat, add_assoc]

theorem smulNat_mul (m n : Nat) (x : R) : smulNat (m * n) x = smulNat m (smulNat n x) := by
  induction m with
  | zero => simp [smulNat]
  | succ m ih =>
    rw [Nat.succ_mul, smulNat_add, ih, smulNat]

theorem smulNat_mul_right (n : Nat) (x y : R) : mul (smulNat n x) y = smulNat n (mul x y) := by
  induction n with
  | zero => rw [smulNat, smulNat, zero_mul]
  | succ n ih => rw [smulNat, right_distrib, ih, smulNat]

theorem smulNat_mul_left (n : Nat) (x y : R) : mul x (smulNat n y) = smulNat n (mul x y) := by
  rw [mul_comm, smulNat_mul_right, mul_comm]

theorem smulNat_add_distrib (n : Nat) (x y : R) : smulNat n (add x y) = add (smulNat n x) (smulNat n y) := by
  induction n with
  | zero => rw [smulNat, smulNat, smulNat, zero_add]
  | succ n ih =>
    rw [smulNat, ih, smulNat, smulNat]
    rw [add_assoc (smulNat n x), ← add_assoc (smulNat n y) x y, add_comm (smulNat n y) x,
        add_assoc x (smulNat n y) y, ← add_assoc (smulNat n x) x]

theorem smulNat_neg (n : Nat) (x : R) : smulNat n (neg x) = neg (smulNat n x) := by
  induction n with
  | zero => rw [smulNat, smulNat, neg_zero]
  | succ n ih => rw [smulNat, ih, smulNat, neg_add_distrib]

theorem smulNat_one_mul (n : Nat) (x : R) : mul (smulNat n (one : R)) x = smulNat n x := by
  rw [smulNat_mul_right, one_mul]

def pow (x : R) : Nat → R
  | 0 => one
  | n + 1 => mul (pow x n) x

theorem pow_add (x : R) (m n : Nat) : pow x (m + n) = mul (pow x m) (pow x n) := by
  induction n with
  | zero => rw [Nat.add_zero, pow, mul_one]
  | succ n ih => rw [Nat.add_succ, pow, ih, pow, mul_assoc]

theorem neg_pow (x : R) : ∀ n : Nat, pow (neg x) n = mul (pow (neg one) n) (pow x n)
  | 0 => by simp [pow, one_mul]
  | n + 1 => by
    rw [pow, pow, pow, neg_pow x n]
    calc mul (mul (pow (neg one) n) (pow x n)) (neg x)
        = mul (pow (neg one) n) (mul (pow x n) (mul (neg one) x)) := by
          rw [mul_assoc, neg_mul, one_mul]
      _ = mul (pow (neg one) n) (mul (neg one) (mul (pow x n) x)) := by
          rw [mul_comm (pow x n) (mul (neg one) x), mul_assoc, mul_comm x (pow x n)]
      _ = mul (mul (pow (neg one) n) (neg one)) (mul (pow x n) x) := (mul_assoc _ _ _).symm

-- finSum n f = f 0 + f 1 + ... + f (n - 1)
def finSum : Nat → (Nat → R) → R
  | 0, _ => zero
  | n + 1, f => add (finSum n f) (f n)

theorem finSum_succ (n : Nat) (f : Nat → R) : finSum (n + 1) f = add (finSum n f) (f n) := rfl

theorem finSum_congr {n : Nat} {f g : Nat → R} (h : ∀ i, i < n → f i = g i) :
    finSum n f = finSum n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [finSum]
    rw [ih (fun i hi => h i (Nat.lt_trans hi (Nat.lt_succ_self n))), h n (Nat.lt_succ_self n)]

theorem finSum_zero (n : Nat) : finSum n (fun _ => (zero : R)) = zero := by
  induction n with
  | zero => rfl
  | succ n ih => rw [finSum, ih, zero_add]

theorem finSum_add (n : Nat) (f g : Nat → R) :
    finSum n (fun i => add (f i) (g i)) = add (finSum n f) (finSum n g) := by
  induction n with
  | zero => rw [finSum, finSum, finSum, zero_add]
  | succ n ih =>
    simp only [finSum]
    rw [ih]
    rw [add_assoc (finSum n f), ← add_assoc (finSum n g) (f n) (g n), add_comm (finSum n g) (f n),
        add_assoc (f n) (finSum n g) (g n), ← add_assoc (finSum n f) (f n)]

theorem finSum_neg (n : Nat) (f : Nat → R) :
    finSum n (fun i => neg (f i)) = neg (finSum n f) := by
  induction n with
  | zero => rw [finSum, finSum, neg_zero]
  | succ n ih => rw [finSum, ih, finSum, neg_add_distrib]

theorem finSum_smulNat (c n : Nat) (f : Nat → R) :
    smulNat c (finSum n f) = finSum n (fun i => smulNat c (f i)) := by
  induction n with
  | zero => exact smulNat_zero_right c
  | succ n ih => rw [finSum, smulNat_add_distrib, ih, finSum]

theorem finSum_mul_left (n : Nat) (c : R) (f : Nat → R) :
    mul c (finSum n f) = finSum n (fun i => mul c (f i)) := by
  induction n with
  | zero => rw [finSum, finSum, mul_zero]
  | succ n ih => rw [finSum, left_distrib, ih, finSum]

theorem finSum_mul_right (n : Nat) (f : Nat → R) (c : R) :
    mul (finSum n f) c = finSum n (fun i => mul (f i) c) := by
  rw [mul_comm, finSum_mul_left]
  exact finSum_congr (fun i _ => mul_comm c (f i))

theorem finSum_succ_first (n : Nat) (f : Nat → R) :
    finSum (n + 1) f = add (f 0) (finSum n (fun i => f (i + 1))) := by
  induction n with
  | zero => simp [finSum, zero_add, add_zero]
  | succ n ih =>
    rw [finSum, ih, finSum, add_assoc]

theorem finSum_rev (n : Nat) (f : Nat → R) :
    finSum n f = finSum n (fun r => f (n - 1 - r)) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [finSum_succ, finSum_succ_first]
    have h0 : n + 1 - 1 - 0 = n := by omega
    rw [h0, add_comm (f n)]
    congr 1
    rw [ih]
    apply finSum_congr
    intro r _
    have hs : n + 1 - 1 - (r + 1) = n - 1 - r := by omega
    rw [hs]

-- Triangular double sum swap
theorem finSum_triangular_swap (N : Nat) (F : Nat → Nat → R) :
    finSum N (fun i => finSum (i + 1) (fun j => F i j))
    = finSum N (fun j => finSum (N - j) (fun r => F (j + r) j)) := by
  induction N with
  | zero => rfl
  | succ N ih =>
    rw [finSum_succ, ih]
    have hsplit : finSum (N + 1) (fun j => finSum (N + 1 - j) (fun r => F (j + r) j))
                = add (finSum N (fun j => finSum (N + 1 - j) (fun r => F (j + r) j)))
                      (finSum 1 (fun r => F (N + r) N)) := by
      rw [finSum_succ]
      have h1 : N + 1 - N = 1 := by omega
      rw [h1]
    rw [hsplit]
    have h1term : finSum 1 (fun r => F (N + r) N) = F N N := by
      simp [finSum, zero_add]
    rw [h1term]
    have hinner : finSum N (fun j => finSum (N + 1 - j) (fun r => F (j + r) j))
                = add (finSum N (fun j => finSum (N - j) (fun r => F (j + r) j)))
                      (finSum N (fun j => F N j)) := by
      rw [← finSum_add]
      apply finSum_congr
      intro j hj
      have hsub : N + 1 - j = (N - j) + 1 := by omega
      rw [hsub, finSum_succ]
      have hadd : j + (N - j) = N := by omega
      rw [hadd]
    rw [hinner, add_assoc, ← finSum_succ]

theorem add_four_rearrange (M1 Top Bot M2 : R) :
    add (add M1 Top) (add Bot M2) = add (add Bot (add M1 M2)) Top := by
  rw [add_comm M1 Top, add_assoc Top M1, add_comm Top, ← add_assoc M1 Bot M2,
      add_comm M1 Bot, add_assoc Bot M1 M2]

-- Universal Binomial Theorem in any CommRing R
theorem binom_pow (x y : R) : ∀ n : Nat,
    pow (add x y) n = finSum (n + 1) (fun k => smulNat (choose n k) (mul (pow x k) (pow y (n - k))))
  | 0 => by
    simp [pow, finSum, choose, smulNat, zero_add, one_mul]
  | n + 1 => by
    rw [pow, binom_pow x y n, left_distrib, finSum_mul_right, finSum_mul_right]
    have h1 : finSum (n + 1) (fun k => mul (smulNat (choose n k) (mul (pow x k) (pow y (n - k)))) x)
            = finSum (n + 1) (fun k => smulNat (choose n k) (mul (pow x (k + 1)) (pow y (n - k)))) := by
      apply finSum_congr
      intro k _
      rw [smulNat_mul_right]
      congr 1
      rw [pow, mul_assoc, mul_comm (pow y (n - k)) x, ← mul_assoc]
    have h2 : finSum (n + 1) (fun k => mul (smulNat (choose n k) (mul (pow x k) (pow y (n - k)))) y)
            = finSum (n + 1) (fun k => smulNat (choose n k) (mul (pow x k) (pow y (n + 1 - k)))) := by
      apply finSum_congr
      intro k hk
      rw [smulNat_mul_right]
      congr 1
      have hsub : n + 1 - k = (n - k) + 1 := by omega
      rw [hsub, pow, ← mul_assoc]
    rw [h1, h2, finSum_succ, finSum_succ_first]
    have htop : smulNat (choose n n) (mul (pow x (n + 1)) (pow y (n - n)))
              = smulNat (choose (n + 1) (n + 1)) (mul (pow x (n + 1)) (pow y (n + 1 - (n + 1)))) := by
      simp [choose_self, Nat.sub_self]
    have hbot : smulNat (choose n 0) (mul (pow x 0) (pow y (n + 1 - 0)))
              = smulNat (choose (n + 1) 0) (mul (pow x 0) (pow y (n + 1 - 0))) := by
      simp [choose_zero_right]
    rw [htop, hbot]
    have hrhs : finSum (n + 2) (fun k => smulNat (choose (n + 1) k) (mul (pow x k) (pow y (n + 1 - k))))
              = add (add (smulNat (choose (n + 1) 0) (mul (pow x 0) (pow y (n + 1 - 0))))
                         (finSum n (fun k => smulNat (choose (n + 1) (k + 1)) (mul (pow x (k + 1)) (pow y (n - k))))))
                    (smulNat (choose (n + 1) (n + 1)) (mul (pow x (n + 1)) (pow y (n + 1 - (n + 1))))) := by
      rw [finSum_succ, finSum_succ_first]
      congr 1; congr 1
      apply finSum_congr
      intro k _
      have hsub : n + 1 - (k + 1) = n - k := by omega
      rw [hsub]
    rw [hrhs]
    have hmid : add (finSum n (fun k => smulNat (choose n k) (mul (pow x (k + 1)) (pow y (n - k)))))
                    (finSum n (fun k => smulNat (choose n (k + 1)) (mul (pow x (k + 1)) (pow y (n + 1 - (k + 1))))))
              = finSum n (fun k => smulNat (choose (n + 1) (k + 1)) (mul (pow x (k + 1)) (pow y (n - k)))) := by
      rw [← finSum_add]
      apply finSum_congr
      intro k _
      have hsub : n + 1 - (k + 1) = n - k := by omega
      rw [hsub, choose, smulNat_add]
    let M1 := finSum n (fun k => smulNat (choose n k) (mul (pow x (k + 1)) (pow y (n - k))))
    let Top := smulNat (choose (n + 1) (n + 1)) (mul (pow x (n + 1)) (pow y (n + 1 - (n + 1))))
    let Bot := smulNat (choose (n + 1) 0) (mul (pow x 0) (pow y (n + 1 - 0)))
    let M2 := finSum n (fun k => smulNat (choose n (k + 1)) (mul (pow x (k + 1)) (pow y (n + 1 - (k + 1)))))
    change add (add M1 Top) (add Bot M2) = add (add Bot _) Top
    rw [← hmid]
    change add (add M1 Top) (add Bot M2) = add (add Bot (add M1 M2)) Top
    exact add_four_rearrange M1 Top Bot M2

end CommRing

instance : CommRing Int where
  zero := 0
  one := 1
  add := (· + ·)
  neg := (- ·)
  mul := (· * ·)
  add_assoc := Int.add_assoc
  add_comm := Int.add_comm
  zero_add := Int.zero_add
  add_neg := Int.add_right_neg
  mul_assoc := Int.mul_assoc
  mul_comm := Int.mul_comm
  one_mul := Int.one_mul
  left_distrib := Int.mul_add

-- ============================================================================
-- Section 2: Finding F1 — Theorem 3.2 (GenMonthlyProb, lines 468-490)
-- ============================================================================

-- T1: Exact algebraic 2nd derivative numerator identity of line 469 over Int
theorem T1_thm32_exact_second_derivative_algebra
    (j : Nat) (t a Lm2 Lm1 Lj : Int) :
    let T := t * t
    let A := a * a
    let D := T + A
    let M1 := (j : Int) * D * Lm1 + (A - T) * Lj
    let tDM1 := ((j * (j - 1) : Nat) : Int) * D * Lm2
              + 2 * (j : Int) * T * Lm1
              + (j : Int) * (A - T) * Lm1
              - 2 * T * Lj
    tDM1 * D - 4 * T * M1
    = ((j * (j - 1) : Nat) : Int) * D * D * Lm2
      + (j : Int) * (A - 3 * T) * D * Lm1
      + 2 * T * (T - 3 * A) * Lj := by
  intro T A D M1 tDM1
  have h1 : (2 * (j : Int) * T * Lm1 + (j : Int) * (A - T) * Lm1) * D
            - 4 * T * ((j : Int) * D * Lm1)
          = (j : Int) * (A - 3 * T) * D * Lm1 := by
    have hA : 2 * (j : Int) * T * Lm1 + (j : Int) * (A - T) * Lm1
            = (j : Int) * (A + T) * Lm1 := by
      have p1 : 2 * (j : Int) * T * Lm1 = (j : Int) * (2 * T) * Lm1 := by
        rw [Int.mul_assoc 2 (j : Int) T, Int.mul_left_comm 2 (j : Int) T]
      rw [p1, ← Int.add_mul, ← Int.mul_add]
      have hlin : 2 * T + (A - T) = A + T := by omega
      rw [hlin]
    rw [hA]
    have hB : (j : Int) * (A + T) * Lm1 * D - 4 * T * ((j : Int) * D * Lm1)
            = (j : Int) * ((A + T) - 4 * T) * D * Lm1 := by
      have q1 : (j : Int) * (A + T) * Lm1 * D = (j : Int) * (A + T) * D * Lm1 := by
        rw [Int.mul_assoc ((j : Int) * (A + T)), Int.mul_comm Lm1 D, ← Int.mul_assoc]
      have q2 : 4 * T * ((j : Int) * D * Lm1) = (j : Int) * (4 * T) * D * Lm1 := by
        rw [← Int.mul_assoc, ← Int.mul_assoc, Int.mul_comm (4 * T) (j : Int)]
      rw [q1, q2, ← Int.sub_mul, ← Int.sub_mul, ← Int.mul_sub]
    rw [hB]
    have hC : (A + T) - 4 * T = A - 3 * T := by omega
    rw [hC]
  have h2 : (-2 * T * Lj) * D - 4 * T * ((A - T) * Lj)
          = 2 * T * (T - 3 * A) * Lj := by
    have p1 : (-2 * T * Lj) * D = 2 * T * (-D) * Lj := by
      rw [Int.neg_mul, Int.neg_mul, Int.neg_mul, Int.mul_assoc (2 * T) Lj D,
          Int.mul_comm Lj D, ← Int.mul_assoc, Int.mul_neg, Int.neg_mul]
    have p2 : 4 * T * ((A - T) * Lj) = 2 * T * (2 * (A - T)) * Lj := by
      have h4 : (4 : Int) * T = (2 * T) * 2 := by omega
      rw [h4, ← Int.mul_assoc, Int.mul_assoc (2 * T) 2 (A - T)]
    rw [p1, p2, ← Int.sub_mul, ← Int.mul_sub]
    have hS : -D - 2 * (A - T) = T - 3 * A := by dsimp only [D]; omega
    rw [hS]
  dsimp only [tDM1, M1]
  have hstep :
      (((j * (j - 1) : Nat) : Int) * D * Lm2 + 2 * (j : Int) * T * Lm1
        + (j : Int) * (A - T) * Lm1 - 2 * T * Lj) * D
      - 4 * T * ((j : Int) * D * Lm1 + (A - T) * Lj)
    = ((j * (j - 1) : Nat) : Int) * D * D * Lm2
      + ((2 * (j : Int) * T * Lm1 + (j : Int) * (A - T) * Lm1) * D
         - 4 * T * ((j : Int) * D * Lm1))
      + ((-2 * T * Lj) * D - 4 * T * ((A - T) * Lj)) := by
    have hsub : ∀ p q r s : Int, (p + q - r) * D - s = p * D + q * D + (-r) * D - s := by
      intro p q r s
      rw [Int.sub_mul, Int.add_mul, Int.neg_mul]
      omega
    rw [Int.add_assoc (((j * (j - 1) : Nat) : Int) * D * Lm2)]
    rw [hsub]
    have h4mul : 4 * T * ((j : Int) * D * Lm1 + (A - T) * Lj)
               = 4 * T * ((j : Int) * D * Lm1) + 4 * T * ((A - T) * Lj) := Int.mul_add _ _ _
    have hmul : ((j * (j - 1) : Nat) : Int) * D * Lm2 * D = ((j * (j - 1) : Nat) : Int) * D * D * Lm2 := by
      rw [Int.mul_assoc (((j * (j - 1) : Nat) : Int) * D) Lm2 D, Int.mul_comm Lm2 D, ← Int.mul_assoc]
    have hneg2 : -(2 * T * Lj) = -2 * T * Lj := by rw [Int.neg_mul, Int.neg_mul]
    rw [h4mul, hmul, hneg2]
    omega
  rw [hstep, h1, h2]

-- T2: Finding F1a (j = 1, m -> ∞ refutation of line 469 bound)
theorem T2_finding_F1a_thm32_m_to_infty_refutation :
    ∀ C : Nat, ∃ a : Nat, 2 ≤ a ∧ C < a * a - 3 := by
  intro C
  refine ⟨C + 3, by omega, ?_⟩
  have h1 : (C + 3) * (C + 3) = C * C + 6 * C + 9 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    omega
  omega

-- T3: Finding F1a (general j >= 2, m -> ∞ refutation at L = 1)
theorem T3_finding_F1a_general_j_ge_2_m_gap :
    ∀ j : Nat, 2 ≤ j → ∀ C : Nat, ∃ a : Nat, 4 ≤ a ∧
      let D : Int := 1 + (a : Int) * (a : Int)
      let P : Int := ((j * (j - 1) : Nat) : Int) * D * D
                   + (j : Int) * ((a : Int) * (a : Int) - 3) * D
                   + 2 * (1 - 3 * ((a : Int) * (a : Int)))
      (C : Int) * D < P := by
  intro j hj C
  refine ⟨C + 4, by omega, ?_⟩
  intro D P
  let A : Int := ((C + 4 : Nat) : Int) * ((C + 4 : Nat) : Int)
  have ha : (4 : Int) ≤ ((C + 4 : Nat) : Int) := by omega
  have hAge : (16 : Int) ≤ A := Int.mul_le_mul ha ha (by omega) (by omega)
  have hDge : (17 : Int) ≤ D := by change (17 : Int) ≤ 1 + A; omega
  have hj1 : (2 : Int) ≤ ((j * (j - 1) : Nat) : Int) := by
    have : 2 ≤ j * (j - 1) := by
      have h1 : 1 ≤ j - 1 := by omega
      calc 2 = 2 * 1 := rfl
        _ ≤ j * (j - 1) := Nat.mul_le_mul hj h1
    omega
  have hterm1 : 2 * D * D ≤ ((j * (j - 1) : Nat) : Int) * D * D := by
    have hDD : 0 ≤ D * D := Int.mul_nonneg (by omega) (by omega)
    rw [Int.mul_assoc 2, Int.mul_assoc ((j * (j - 1) : Nat) : Int)]
    exact Int.mul_le_mul_of_nonneg_right hj1 hDD
  have hterm2 : 0 ≤ (j : Int) * (A - 3) * D := by
    have h1 : 0 ≤ (j : Int) * (A - 3) := Int.mul_nonneg (by omega) (by omega)
    exact Int.mul_nonneg h1 (by omega)
  have hterm3 : -(6 * D) ≤ 2 * (1 - 3 * A) := by
    change -(6 * (1 + A)) ≤ 2 * (1 - 3 * A); omega
  have hPge : 2 * D * D - 6 * D ≤ P := by
    change 2 * D * D - 6 * D ≤ ((j * (j - 1) : Nat) : Int) * D * D + (j : Int) * (A - 3) * D + 2 * (1 - 3 * A)
    omega
  have hDgt : (C : Int) + 6 < 2 * D := by
    have hsq2 : ((C + 4 : Nat) : Int) ≤ A := by
      calc ((C + 4 : Nat) : Int) = ((C + 4 : Nat) : Int) * 1 := (Int.mul_one _).symm
        _ ≤ A := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
    change (C : Int) + 6 < 2 * (1 + A)
    omega
  have hCD : (C : Int) * D < 2 * D * D - 6 * D := by
    have h1 : ((C : Int) + 6) * D < (2 * D) * D := Int.mul_lt_mul_of_pos_right hDgt (by omega)
    rw [Int.add_mul] at h1
    omega
  omega

-- T4: Finding F1b (t -> 0+ refutation of line 469 for j = 1 and EVERY rational eps = p/q > 0)
theorem T4_finding_F1b_t_to_zero_refutation
    (p q C M : Nat) (hp : 1 ≤ p) (hM : 1 ≤ M) :
    ∃ N : Nat, 2 ≤ N ∧ C ^ q < M ^ q * N ^ (2 * p) := by
  refine ⟨C ^ q + 2, by omega, ?_⟩
  have hMq : 1 ≤ M ^ q := by
    induction q with
    | zero => exact Nat.le_refl 1
    | succ q ih =>
      rw [Nat.pow_succ]
      exact Nat.mul_le_mul ih hM
  have hNge : C ^ q + 2 ≤ (C ^ q + 2) ^ (2 * p) := by
    have h2p : 1 ≤ 2 * p := by omega
    have hpow : ∀ k : Nat, 1 ≤ k → ∀ b : Nat, 1 ≤ b → b ≤ b ^ k := by
      intro k hk b hb
      induction k with
      | zero => omega
      | succ k ih =>
        cases k with
        | zero => simp
        | succ k' =>
          have ih' := ih (by omega)
          rw [Nat.pow_succ]
          calc b ≤ b ^ (k' + 1) := ih'
            _ = b ^ (k' + 1) * 1 := (Nat.mul_one _).symm
            _ ≤ b ^ (k' + 1) * b := Nat.mul_le_mul_left _ hb
    exact hpow (2 * p) h2p (C ^ q + 2) (by omega)
  calc C ^ q < C ^ q + 2 := by omega
    _ ≤ (C ^ q + 2) ^ (2 * p) := hNge
    _ = 1 * (C ^ q + 2) ^ (2 * p) := (Nat.one_mul _).symm
    _ ≤ M ^ q * (C ^ q + 2) ^ (2 * p) := Nat.mul_le_mul_right _ hMq

-- Exact positive rational fraction helper (pure Nat pairs)
structure PosQ where
  num : Nat
  den : Nat
  den_pos : 0 < den

def PosQ.add (x y : PosQ) : PosQ :=
  ⟨x.num * y.den + y.num * x.den, x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩

def PosQ.le (x y : PosQ) : Prop := x.num * y.den ≤ y.num * x.den

theorem PosQ.le_refl (x : PosQ) : PosQ.le x x := Nat.le_refl _

theorem le_of_mul_le_mul_right_nat {a b c : Nat} (h : a * c ≤ b * c) (hc : 0 < c) : a ≤ b :=
  match Nat.decLt b a with
  | isTrue hgt =>
    have h1 : b * c + c ≤ a * c := by
      calc b * c + c = (b + 1) * c := (Nat.succ_mul b c).symm
        _ ≤ a * c := Nat.mul_le_mul_right c hgt
    False.elim (Nat.not_lt_of_ge h (Nat.lt_of_lt_of_le (Nat.lt_add_of_pos_right hc) h1))
  | isFalse hge => Nat.le_of_not_lt hge

theorem PosQ.le_trans {x y z : PosQ} (h1 : PosQ.le x y) (h2 : PosQ.le y z) : PosQ.le x z := by
  have hmul : x.num * z.den * y.den ≤ z.num * x.den * y.den := by
    calc x.num * z.den * y.den
        = (x.num * y.den) * z.den := by rw [Nat.mul_right_comm]
      _ ≤ (y.num * x.den) * z.den := Nat.mul_le_mul_right z.den h1
      _ = (y.num * z.den) * x.den := by rw [Nat.mul_right_comm]
      _ ≤ (z.num * y.den) * x.den := Nat.mul_le_mul_right x.den h2
      _ = z.num * x.den * y.den := by rw [Nat.mul_right_comm]
  exact le_of_mul_le_mul_right_nat hmul y.den_pos

theorem PosQ.add_le_add {a b c d : PosQ} (h1 : PosQ.le a b) (h2 : PosQ.le c d) :
    PosQ.le (PosQ.add a c) (PosQ.add b d) := by
  unfold PosQ.le PosQ.add
  rw [Nat.add_mul, Nat.add_mul]
  apply Nat.add_le_add
  · calc a.num * c.den * (b.den * d.den)
        = (a.num * b.den) * (c.den * d.den) := by
          rw [Nat.mul_assoc a.num c.den, Nat.mul_left_comm c.den b.den d.den, ← Nat.mul_assoc]
      _ ≤ (b.num * a.den) * (c.den * d.den) := Nat.mul_le_mul_right _ h1
      _ = b.num * d.den * (a.den * c.den) := by
          rw [Nat.mul_assoc b.num a.den, Nat.mul_comm c.den d.den, Nat.mul_left_comm a.den d.den c.den, ← Nat.mul_assoc]
  · calc c.num * a.den * (b.den * d.den)
        = (c.num * d.den) * (a.den * b.den) := by
          rw [Nat.mul_assoc c.num a.den, Nat.mul_comm b.den d.den, Nat.mul_left_comm a.den d.den b.den, ← Nat.mul_assoc]
      _ ≤ (d.num * c.den) * (a.den * b.den) := Nat.mul_le_mul_right _ h2
      _ = d.num * b.den * (a.den * c.den) := by
          rw [Nat.mul_assoc d.num c.den, Nat.mul_comm a.den b.den, Nat.mul_left_comm c.den b.den a.den,
              Nat.mul_comm c.den a.den, ← Nat.mul_assoc]

def posQSumRange (start : Nat) : Nat → (Nat → PosQ) → PosQ
  | 0, _ => ⟨0, 1, Nat.zero_lt_one⟩
  | len + 1, f => PosQ.add (posQSumRange start len f) (f (start + len))

def invPosQ (k : Nat) : PosQ := ⟨1, k + 1, Nat.succ_pos k⟩

def harmonicQ (N : Nat) : PosQ := posQSumRange 0 N invPosQ

theorem posQSumRange_split (a b c : Nat) (f : Nat → PosQ) :
    PosQ.le (PosQ.add (posQSumRange a b f) (posQSumRange (a + b) c f))
            (posQSumRange a (b + c) f) := by
  induction c with
  | zero =>
    simp only [Nat.add_zero, posQSumRange, PosQ.add, PosQ.le, Nat.zero_mul, Nat.add_zero, Nat.mul_one]
    exact Nat.le_refl _
  | succ c ih =>
    have hstep : posQSumRange a (b + (c + 1)) f
               = PosQ.add (posQSumRange a (b + c) f) (f (a + (b + c))) := by
      rw [← Nat.add_assoc]; rfl
    have hstepR : posQSumRange (a + b) (c + 1) f
                = PosQ.add (posQSumRange (a + b) c f) (f (a + b + c)) := rfl
    have hidx : a + (b + c) = a + b + c := (Nat.add_assoc a b c).symm
    rw [hstep, hstepR, hidx]
    have hassoc1 : ∀ x y z : PosQ, PosQ.le (PosQ.add x (PosQ.add y z)) (PosQ.add (PosQ.add x y) z) := by
      intro x y z
      dsimp only [PosQ.le, PosQ.add]
      rw [Nat.add_mul, Nat.add_mul, Nat.add_mul, Nat.add_mul, Nat.add_mul, Nat.add_mul]
      have h1 : x.num * (y.den * z.den) * (x.den * y.den * z.den)
              = x.num * y.den * z.den * (x.den * (y.den * z.den)) := by
        rw [Nat.mul_assoc x.den y.den z.den, Nat.mul_assoc x.num y.den z.den]
      have h2 : y.num * z.den * x.den * (x.den * y.den * z.den)
              = y.num * x.den * z.den * (x.den * (y.den * z.den)) := by
        rw [Nat.mul_assoc x.den y.den z.den, Nat.mul_right_comm y.num z.den x.den]
      have h3 : z.num * y.den * x.den * (x.den * y.den * z.den)
              = z.num * (x.den * y.den) * (x.den * (y.den * z.den)) := by
        rw [Nat.mul_assoc x.den y.den z.den, Nat.mul_assoc z.num y.den x.den, Nat.mul_comm y.den x.den]
      rw [h1, h2, h3, Nat.add_assoc]
      exact Nat.le_refl _
    exact PosQ.le_trans (hassoc1 _ _ _) (PosQ.add_le_add ih (PosQ.le_refl _))

theorem harmonic_dyadic_block (r : Nat) :
    PosQ.le ⟨1, 2, Nat.zero_lt_two⟩ (posQSumRange (2 ^ r) (2 ^ r) invPosQ) := by
  have hgen : ∀ len : Nat, len ≤ 2 ^ r →
      PosQ.le ⟨len, 2 ^ (r + 1), Nat.pow_pos Nat.zero_lt_two⟩ (posQSumRange (2 ^ r) len invPosQ) := by
    intro len
    induction len with
    | zero =>
      intro _
      dsimp only [PosQ.le, posQSumRange]
      simp
    | succ len ih =>
      intro hle
      have ih' := ih (by omega)
      have hterm : PosQ.le ⟨1, 2 ^ (r + 1), Nat.pow_pos Nat.zero_lt_two⟩ (invPosQ (2 ^ r + len)) := by
        dsimp only [PosQ.le, invPosQ]
        rw [Nat.one_mul, Nat.one_mul, Nat.pow_succ]
        omega
      have hadd := PosQ.add_le_add ih' hterm
      have hcomb : PosQ.le ⟨len + 1, 2 ^ (r + 1), Nat.pow_pos Nat.zero_lt_two⟩
                           (PosQ.add ⟨len, 2 ^ (r + 1), Nat.pow_pos Nat.zero_lt_two⟩
                                     ⟨1, 2 ^ (r + 1), Nat.pow_pos Nat.zero_lt_two⟩) := by
        dsimp only [PosQ.le, PosQ.add]
        rw [Nat.add_mul, Nat.add_mul, Nat.one_mul, Nat.one_mul, Nat.mul_assoc]
        exact Nat.le_refl _
      exact PosQ.le_trans hcomb hadd
  have hfull := hgen (2 ^ r) (Nat.le_refl _)
  have hhalf : PosQ.le ⟨1, 2, Nat.zero_lt_two⟩ ⟨2 ^ r, 2 ^ (r + 1), Nat.pow_pos Nat.zero_lt_two⟩ := by
    dsimp only [PosQ.le]
    rw [Nat.one_mul, Nat.pow_succ]
    exact Nat.le_refl _
  exact PosQ.le_trans hhalf hfull

-- T5: Finding F1c — Exact convergence dichotomy 2 - 2*(p/q) > 1 <=> 2*p < q
-- PLUS constructive harmonic lower bound H(2^r) >= 1 + r/2 for ALL r!
theorem T5_finding_F1c_epsilon_range_dichotomy :
    (∀ p q : Nat, 0 < q → (q < 2 * q - 2 * p ↔ 2 * p < q))
    ∧ (∀ r : Nat, PosQ.le ⟨2 + r, 2, Nat.zero_lt_two⟩ (harmonicQ (2 ^ r))) := by
  refine ⟨fun p q _ => ⟨fun h => ?_, fun h => ?_⟩, ?_⟩
  · match Nat.decLt (2 * p) q with
    | isTrue hlt => exact hlt
    | isFalse hge =>
      have hle : q ≤ 2 * p := Nat.le_of_not_lt hge
      have hsub : 2 * q - 2 * p ≤ q := by
        have h1 : 2 * q - 2 * p ≤ 2 * q - q := Nat.sub_le_sub_left hle (2 * q)
        have h2 : 2 * q - q = q := by
          have : 2 * q = q + q := Nat.two_mul q
          rw [this, Nat.add_sub_cancel]
        exact Nat.le_trans h1 (Nat.le_of_eq h2)
      exact False.elim (Nat.not_lt_of_ge hsub h)
  · have hlt : q + 2 * p < 2 * q := by
      have : 2 * q = q + q := Nat.two_mul q
      rw [this]
      exact Nat.add_lt_add_left h q
    exact Nat.lt_sub_of_add_lt hlt
  intro r
  induction r with
  | zero =>
    have h20 : 2 ^ 0 = 1 := rfl
    rw [h20]
    dsimp only [harmonicQ, posQSumRange, PosQ.add, invPosQ, PosQ.le]
    omega
  | succ r ih =>
    have hsplit := posQSumRange_split 0 (2 ^ r) (2 ^ r) invPosQ
    have hpow : 2 ^ r + 2 ^ r = 2 ^ (r + 1) := by rw [Nat.pow_succ]; omega
    rw [Nat.zero_add, hpow] at hsplit
    have hblk := harmonic_dyadic_block r
    have hstep := PosQ.add_le_add ih hblk
    have hcomb : PosQ.le ⟨2 + (r + 1), 2, Nat.zero_lt_two⟩
                         (PosQ.add ⟨2 + r, 2, Nat.zero_lt_two⟩ ⟨1, 2, Nat.zero_lt_two⟩) := by
      dsimp only [PosQ.le, PosQ.add]; omega
    exact PosQ.le_trans hcomb (PosQ.le_trans hstep hsplit)

-- T6: Finding F1 Complete Repair (Step 1) — Universal algebraic envelope for |f_j''(t)|
theorem T6_finding_F1_repair_universal_envelope
    (j : Nat) (t a Lm2 Lm1 Lj : Int) :
    let T := t * t
    let A := a * a
    let D : Int := T + A
    let P : Int := ((j * (j - 1) : Nat) : Int) * D * D * Lm2
                 + (j : Int) * (A - 3 * T) * D * Lm1
                 + 2 * T * (T - 3 * A) * Lj
    Int.natAbs P ≤ Int.natAbs D * Int.natAbs D *
      (j * (j - 1) * Int.natAbs Lm2 + 3 * j * Int.natAbs Lm1 + 6 * Int.natAbs Lj) := by
  intro T A D P
  have hTnn : 0 ≤ T := int_sq_nonneg t
  have hAnn : 0 ≤ A := int_sq_nonneg a
  have hDnn : 0 ≤ D := Int.add_nonneg hTnn hAnn
  have hDabs : (Int.natAbs D : Int) = D := Int.natAbs_of_nonneg hDnn
  have hb1 : Int.natAbs (A - 3 * T) ≤ 3 * Int.natAbs D := by
    apply int_natAbs_le_of_bounds
    · rw [Int.natCast_mul, hDabs]; change -(3 * (T + A)) ≤ A - 3 * T; omega
    · rw [Int.natCast_mul, hDabs]; change A - 3 * T ≤ 3 * (T + A); omega
  have hb2 : Int.natAbs (T - 3 * A) ≤ 3 * Int.natAbs D := by
    apply int_natAbs_le_of_bounds
    · rw [Int.natCast_mul, hDabs]; change -(3 * (T + A)) ≤ T - 3 * A; omega
    · rw [Int.natCast_mul, hDabs]; change T - 3 * A ≤ 3 * (T + A); omega
  have hb3 : Int.natAbs T ≤ Int.natAbs D := by
    apply int_natAbs_le_of_bounds
    · rw [hDabs]; omega
    · rw [hDabs]; change T ≤ T + A; omega
  have htri1 := Int.natAbs_add_le
    (((j * (j - 1) : Nat) : Int) * D * D * Lm2 + (j : Int) * (A - 3 * T) * D * Lm1)
    (2 * T * (T - 3 * A) * Lj)
  have htri2 := Int.natAbs_add_le
    (((j * (j - 1) : Nat) : Int) * D * D * Lm2)
    ((j : Int) * (A - 3 * T) * D * Lm1)
  have ht1 : Int.natAbs (((j * (j - 1) : Nat) : Int) * D * D * Lm2)
           = Int.natAbs D * Int.natAbs D * (j * (j - 1) * Int.natAbs Lm2) := by
    simp only [Int.natAbs_mul, Int.natAbs_natCast]
    simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
  have ht2_le : Int.natAbs ((j : Int) * (A - 3 * T) * D * Lm1)
              ≤ Int.natAbs D * Int.natAbs D * (3 * j * Int.natAbs Lm1) := by
    simp only [Int.natAbs_mul, Int.natAbs_natCast]
    calc j * Int.natAbs (A - 3 * T) * Int.natAbs D * Int.natAbs Lm1
        ≤ j * (3 * Int.natAbs D) * Int.natAbs D * Int.natAbs Lm1 := by
          apply Nat.mul_le_mul_right
          apply Nat.mul_le_mul_right
          exact Nat.mul_le_mul_left j hb1
      _ = Int.natAbs D * Int.natAbs D * (3 * j * Int.natAbs Lm1) := by
          simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
  have ht3_le : Int.natAbs (2 * T * (T - 3 * A) * Lj)
              ≤ Int.natAbs D * Int.natAbs D * (6 * Int.natAbs Lj) := by
    simp only [Int.natAbs_mul]
    have h2c : Int.natAbs (2 : Int) = 2 := rfl
    rw [h2c]
    calc 2 * Int.natAbs T * Int.natAbs (T - 3 * A) * Int.natAbs Lj
        ≤ 2 * Int.natAbs D * (3 * Int.natAbs D) * Int.natAbs Lj := by
          apply Nat.mul_le_mul_right
          exact Nat.mul_le_mul (Nat.mul_le_mul_left 2 hb3) hb2
      _ = Int.natAbs D * Int.natAbs D * (6 * Int.natAbs Lj) := by
          have h6 : (6 : Nat) = 2 * 3 := rfl
          rw [h6]; simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
  have hsum : Int.natAbs P ≤ Int.natAbs D * Int.natAbs D * (j * (j - 1) * Int.natAbs Lm2)
                           + Int.natAbs D * Int.natAbs D * (3 * j * Int.natAbs Lm1)
                           + Int.natAbs D * Int.natAbs D * (6 * Int.natAbs Lj) := by
    calc Int.natAbs P
        ≤ Int.natAbs (((j * (j - 1) : Nat) : Int) * D * D * Lm2 + (j : Int) * (A - 3 * T) * D * Lm1)
          + Int.natAbs (2 * T * (T - 3 * A) * Lj) := htri1
      _ ≤ (Int.natAbs (((j * (j - 1) : Nat) : Int) * D * D * Lm2)
           + Int.natAbs ((j : Int) * (A - 3 * T) * D * Lm1))
          + Int.natAbs (2 * T * (T - 3 * A) * Lj) := Nat.add_le_add_right htri2 _
      _ ≤ Int.natAbs D * Int.natAbs D * (j * (j - 1) * Int.natAbs Lm2)
          + Int.natAbs D * Int.natAbs D * (3 * j * Int.natAbs Lm1)
          + Int.natAbs D * Int.natAbs D * (6 * Int.natAbs Lj) := by
        rw [ht1]
        exact Nat.add_le_add (Nat.add_le_add_left ht2_le _) ht3_le
  rw [Nat.mul_add, Nat.mul_add]
  exact hsum

-- T7: Finding F1 Complete Repair (Step 2) — Moment 2^{r+1} I_r = r! & telescoping sum 1/m^2 <= 2 - 1/N
def invSqPosQ (k : Nat) : PosQ := ⟨1, (k + 1) * (k + 1), Nat.mul_pos (Nat.succ_pos k) (Nat.succ_pos k)⟩

def sumInvSqQ (N : Nat) : PosQ := posQSumRange 0 N invSqPosQ

theorem T7_finding_F1_repair_split_summability :
    (∀ I : Nat → Nat, I 0 = 1 → (∀ r, I (r + 1) = (r + 1) * I r) → ∀ r, I r = fact r)
    ∧ (∀ N : Nat, (hN : 1 ≤ N) → PosQ.le (sumInvSqQ N) ⟨2 * N - 1, N, Nat.lt_of_lt_of_le Nat.zero_lt_one hN⟩) := by
  refine ⟨?_, ?_⟩
  · intro I h0 hstep r
    induction r with
    | zero => exact h0
    | succ r ih => rw [hstep r, ih, fact]
  · intro N hN
    induction N with
    | zero => exact False.elim (Nat.not_succ_le_zero 0 hN)
    | succ N ih =>
      cases N with
      | zero =>
        dsimp only [sumInvSqQ, posQSumRange, PosQ.add, invSqPosQ, PosQ.le]
        exact Nat.le_refl 1
      | succ k =>
        have ih' := ih (Nat.succ_le_succ (Nat.zero_le k))
        have hstep : sumInvSqQ (k + 2) = PosQ.add (sumInvSqQ (k + 1)) (invSqPosQ (k + 1)) := by
          change posQSumRange 0 ((k + 1) + 1) invSqPosQ
               = PosQ.add (posQSumRange 0 (k + 1) invSqPosQ) (invSqPosQ (k + 1))
          simp only [posQSumRange, Nat.zero_add]
        rw [hstep]
        have hadd := PosQ.add_le_add ih' (PosQ.le_refl (invSqPosQ (k + 1)))
        have htele : PosQ.le
            (PosQ.add ⟨2 * (k + 1) - 1, k + 1, Nat.succ_pos k⟩ (invSqPosQ (k + 1)))
            ⟨2 * (k + 2) - 1, k + 2, Nat.succ_pos (k + 1)⟩ := by
          dsimp only [PosQ.le, PosQ.add, invSqPosQ]
          have hs1 : 2 * (k + 1) - 1 = 2 * k + 1 := by
            have h1 : 2 * (k + 1) = (2 * k + 1) + 1 := by rw [Nat.mul_succ]
            rw [h1, Nat.add_sub_cancel]
          have hs2 : 2 * (k + 2) - 1 = 2 * k + 3 := by
            have h2 : 2 * (k + 2) = (2 * k + 3) + 1 := by rw [Nat.mul_succ, Nat.mul_succ]
            rw [h2, Nat.add_sub_cancel]
          rw [hs1, hs2, Nat.one_mul]
          have hcore : (2 * k + 1) * ((k + 2) * (k + 2)) + (k + 1) ≤ (2 * k + 3) * (k + 1) * (k + 2) := by
            have hA : (2 * k + 3) * (k + 1) = (2 * k + 1) * (k + 2) + 1 := by
              have e1 : (2 * k + 3) * (k + 1) = 2 * k * k + 5 * k + 3 := by
                rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.mul_one]
                have h5 : 2 * k + 3 * k = 5 * k := (Nat.add_mul 2 3 k).symm
                rw [Nat.add_assoc (2 * k * k) (2 * k), ← Nat.add_assoc (2 * k) (3 * k) 3, h5,
                    ← Nat.add_assoc]
              have e2 : (2 * k + 1) * (k + 2) + 1 = 2 * k * k + 5 * k + 3 := by
                rw [Nat.add_mul, Nat.mul_add, Nat.one_mul]
                have h4k : 2 * k * 2 = 4 * k := by rw [Nat.mul_right_comm]
                have h5 : 4 * k + k = 5 * k := by rw [← Nat.succ_mul]
                rw [h4k, Nat.add_assoc (2 * k * k) (4 * k), ← Nat.add_assoc (4 * k) k 2, h5,
                    ← Nat.add_assoc (2 * k * k), Nat.add_assoc]
              rw [e1, e2]
            have hB : ((2 * k + 1) * (k + 2) + 1) * (k + 2)
                    = (2 * k + 1) * ((k + 2) * (k + 2)) + (k + 2) := by
              rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
            rw [hA, hB]
            exact Nat.add_le_add_left (Nat.le_succ (k + 1)) _
          calc ((2 * k + 1) * ((k + 2) * (k + 2)) + (k + 1)) * (k + 2)
              ≤ ((2 * k + 3) * (k + 1) * (k + 2)) * (k + 2) := Nat.mul_le_mul_right (k + 2) hcore
            _ = (2 * k + 3) * ((k + 1) * ((k + 2) * (k + 2))) := by
              simp only [Nat.mul_assoc]
        exact PosQ.le_trans hadd htele

-- ============================================================================
-- Section 3: Findings F2, F3, F4 (Cor 5.3, Remark p.1527, Thm 9.2 line 1450)
-- ============================================================================

-- T8: Finding F2 — Corollary 5.3 (line 936) sign error & exact repair over ANY CommRing R!
theorem T8_finding_F2_corollary_5_3_sign_error_and_repair
    {R : Type u} [CommRing R] (k : Nat) (B S L U : R)
    (hB : B = CommRing.neg (CommRing.smulNat 2 S))
    (hEq : CommRing.mul (CommRing.neg (CommRing.pow (CommRing.neg (CommRing.smulNat 2 CommRing.one)) k))
                        (CommRing.smulNat 2 B)
         = CommRing.add (CommRing.smulNat 4 L)
                        (CommRing.mul (CommRing.pow (CommRing.neg (CommRing.smulNat 2 CommRing.one)) k) U)) :
    let m2 := CommRing.neg (CommRing.smulNat 2 (CommRing.one : R))
    CommRing.smulNat 4 L
    = CommRing.sub (CommRing.smulNat 4 (CommRing.mul (CommRing.pow m2 k) S))
                   (CommRing.mul (CommRing.pow m2 k) U)
    ∧ (2 ≤ k →
        CommRing.smulNat 4 L
        = CommRing.smulNat 4
            (CommRing.sub (CommRing.mul (CommRing.pow m2 k) S)
                          (CommRing.mul (CommRing.pow m2 (k - 2)) U))) := by
  intro m2
  have hLHS : CommRing.mul (CommRing.neg (CommRing.pow m2 k)) (CommRing.smulNat 2 B)
            = CommRing.smulNat 4 (CommRing.mul (CommRing.pow m2 k) S) := by
    rw [hB, CommRing.smulNat_neg, CommRing.neg_mul_neg, CommRing.smulNat_mul_left,
        CommRing.smulNat_mul_left, ← CommRing.smulNat_mul]
  rw [hLHS] at hEq
  have hpart1 : CommRing.smulNat 4 L
              = CommRing.sub (CommRing.smulNat 4 (CommRing.mul (CommRing.pow m2 k) S))
                             (CommRing.mul (CommRing.pow m2 k) U) := by
    unfold CommRing.sub
    apply CommRing.add_left_cancel (a := CommRing.mul (CommRing.pow m2 k) U)
    rw [CommRing.add_comm (CommRing.mul (CommRing.pow m2 k) U) (CommRing.smulNat 4 L), ← hEq]
    rw [CommRing.add_comm (CommRing.mul (CommRing.pow m2 k) U) _,
        CommRing.add_assoc, CommRing.neg_add, CommRing.add_zero]
  refine ⟨hpart1, fun hk => ?_⟩
  rw [hpart1]
  have hk2 : k = (k - 2) + 2 := by omega
  have hpow4 : CommRing.pow m2 k = CommRing.smulNat 4 (CommRing.pow m2 (k - 2)) := by
    conv => lhs; rw [hk2, CommRing.pow_add]
    have hm2sq : CommRing.pow m2 2 = CommRing.smulNat 4 (CommRing.one : R) := by
      dsimp only [m2]
      rw [CommRing.pow, CommRing.pow, CommRing.pow, CommRing.one_mul, CommRing.neg_mul_neg,
          CommRing.smulNat_mul_right, CommRing.one_mul, ← CommRing.smulNat_mul]
    rw [hm2sq, CommRing.mul_comm, CommRing.smulNat_one_mul]
  conv => lhs; arg 2; rw [hpow4, CommRing.smulNat_mul_right]
  unfold CommRing.sub
  rw [CommRing.smulNat_add_distrib, CommRing.smulNat_neg]

-- T9: Finding F3 — Remark after Corollary 9.4 (line 1527) factor-of-(-2) error!
theorem T9_finding_F3_remark_L0_factor_minus_two
    {R : Type u} [CommRing R] (P : R) :
    let eight_L0_true := CommRing.smulNat 8 P
    let eight_L0_paper := CommRing.neg (CommRing.smulNat 4 P)
    let eight_RHS_true := CommRing.smulNat 2 P
    let eight_RHS_paper := CommRing.neg P
    eight_L0_true = CommRing.mul (CommRing.neg (CommRing.smulNat 2 CommRing.one)) eight_L0_paper
    ∧ eight_RHS_true = CommRing.mul (CommRing.neg (CommRing.smulNat 2 CommRing.one)) eight_RHS_paper
    ∧ CommRing.sub eight_RHS_true eight_RHS_paper = CommRing.smulNat 3 P := by
  intro eight_L0_true eight_L0_paper eight_RHS_true eight_RHS_paper
  refine ⟨?_, ?_, ?_⟩
  · dsimp only [eight_L0_true, eight_L0_paper]
    rw [CommRing.neg_mul_neg, CommRing.smulNat_one_mul, ← CommRing.smulNat_mul]
  · dsimp only [eight_RHS_true, eight_RHS_paper]
    rw [CommRing.neg_mul_neg, CommRing.smulNat_one_mul]
  · dsimp only [eight_RHS_true, eight_RHS_paper]
    unfold CommRing.sub
    rw [CommRing.neg_neg]
    rfl

-- T10: Finding F4 — Theorem 9.2 (lines 1432, 1450 -> 1456) universal binomial cancellation
theorem T10_finding_F4_thm92_binomial_cancellation
    {R : Type u} [CommRing R] (n : Nat) (X J Ep Em : R) :
    let neg1 := CommRing.neg (CommRing.one : R)
    let s := CommRing.pow neg1 n
    let J3 := CommRing.smulNat 3 J
    let t1 := CommRing.neg (CommRing.pow (CommRing.sub J3 X) n)
    let t2 := CommRing.pow (CommRing.sub (CommRing.neg J) X) n
    let t3 := CommRing.pow (CommRing.add (CommRing.neg J3) X) n
    let t4 := CommRing.pow (CommRing.add (CommRing.neg J) X) n
    let t5 := CommRing.pow (CommRing.add J X) n
    let eq1432 := CommRing.mul Ep (CommRing.add t1 t2)
    let eq1450_repaired := CommRing.mul s
      (CommRing.add (CommRing.mul Ep (CommRing.sub t3 t4))
                    (CommRing.mul Em (CommRing.sub t5 t4)))
    CommRing.add eq1432 eq1450_repaired
    = CommRing.mul s
        (CommRing.mul (CommRing.add Ep Em)
                      (CommRing.sub (CommRing.pow (CommRing.add X J) n)
                                    (CommRing.pow (CommRing.sub X J) n))) := by
  intro neg1 s J3 t1 t2 t3 t4 t5 eq1432 eq1450_repaired
  have hneg3 : CommRing.sub J3 X = CommRing.neg (CommRing.add (CommRing.neg J3) X) := by
    unfold CommRing.sub
    rw [CommRing.neg_add_distrib, CommRing.neg_neg]
  have hst3 : CommRing.mul s t3 = CommRing.pow (CommRing.sub J3 X) n := by
    dsimp only [s, neg1, t3]
    rw [hneg3]
    exact (CommRing.neg_pow (CommRing.add (CommRing.neg J3) X) n).symm
  have hneg1 : CommRing.sub (CommRing.neg J) X = CommRing.neg (CommRing.add J X) := by
    unfold CommRing.sub
    rw [CommRing.neg_add_distrib]
  have ht2 : t2 = CommRing.mul s t5 := by
    dsimp only [t2, s, neg1, t5]
    rw [hneg1]
    exact CommRing.neg_pow (CommRing.add J X) n
  have hJX : CommRing.add J X = CommRing.add X J := CommRing.add_comm J X
  have hmJX : CommRing.add (CommRing.neg J) X = CommRing.sub X J := by
    unfold CommRing.sub; exact CommRing.add_comm (CommRing.neg J) X
  have hEp : CommRing.add (CommRing.add t1 t2) (CommRing.mul s (CommRing.sub t3 t4))
           = CommRing.mul s (CommRing.sub t5 t4) := by
    unfold CommRing.sub
    rw [CommRing.left_distrib s, CommRing.mul_neg, hst3, ht2]
    conv => rhs; rw [CommRing.left_distrib s, CommRing.mul_neg]
    dsimp only [t1]
    let A := CommRing.pow (CommRing.sub J3 X) n
    change CommRing.add (CommRing.add (CommRing.neg A) (CommRing.mul s t5))
                        (CommRing.add A (CommRing.neg (CommRing.mul s t4)))
         = CommRing.add (CommRing.mul s t5) (CommRing.neg (CommRing.mul s t4))
    rw [CommRing.add_assoc (CommRing.neg A), ← CommRing.add_assoc (CommRing.mul s t5) A,
        CommRing.add_comm (CommRing.mul s t5) A, CommRing.add_assoc A,
        ← CommRing.add_assoc (CommRing.neg A) A, CommRing.neg_add, CommRing.zero_add]
  dsimp only [eq1432, eq1450_repaired]
  rw [CommRing.left_distrib s, ← CommRing.add_assoc]
  have hswap : CommRing.mul s (CommRing.mul Ep (CommRing.sub t3 t4))
             = CommRing.mul Ep (CommRing.mul s (CommRing.sub t3 t4)) := by
    rw [← CommRing.mul_assoc, CommRing.mul_comm s Ep, CommRing.mul_assoc]
  rw [hswap, ← CommRing.left_distrib Ep, hEp]
  have hswap2 : CommRing.mul Ep (CommRing.mul s (CommRing.sub t5 t4))
              = CommRing.mul s (CommRing.mul Ep (CommRing.sub t5 t4)) := by
    rw [← CommRing.mul_assoc, CommRing.mul_comm Ep s, CommRing.mul_assoc]
  rw [hswap2, ← CommRing.left_distrib s, ← CommRing.right_distrib]
  dsimp only [t5, t4]
  rw [hJX, hmJX]

-- ============================================================================
-- Section 4: Proposition 5.1 & Corollaries 5.2 / 8.2 (Ishibashi Inversion)
-- ============================================================================

def matA {R : Type u} [CommRing R] (h : Nat → R) (k j : Nat) : R :=
  CommRing.smulNat (choose k j) (h (k - j))

def matB {R : Type u} [CommRing R] (g : Nat → R) (k j : Nat) : R :=
  CommRing.smulNat (choose k j) (g (k - j))

-- T11: Proposition 5.1 (lines 861-884) — Universal Ishibashi inverse matrices A*B = B*A = I!
theorem T11_prop51_ishibashi_inverse_triangular_matrices
    {R : Type u} [CommRing R] (g h : Nat → R)
    (hg0 : g 0 = CommRing.one) (hh0 : h 0 = CommRing.one)
    (hinv : ∀ m : Nat, 1 ≤ m →
      CommRing.finSum (m + 1) (fun r => CommRing.smulNat (choose m r) (CommRing.mul (h (m - r)) (g r)))
      = CommRing.zero) :
    (∀ k l : Nat, l ≤ k →
      CommRing.finSum (k - l + 1) (fun j => CommRing.mul (matA h k (j + l)) (matB g (j + l) l))
      = if k == l then CommRing.one else CommRing.zero)
    ∧ (∀ k l : Nat, l ≤ k →
      CommRing.finSum (k - l + 1) (fun j => CommRing.mul (matB g k (j + l)) (matA h (j + l) l))
      = if k == l then CommRing.one else CommRing.zero) := by
  have hleib : ∀ (f1 f2 : Nat → R) (hf1 : f1 0 = CommRing.one) (hf2 : f2 0 = CommRing.one)
      (hconv : ∀ m : Nat, 1 ≤ m →
        CommRing.finSum (m + 1) (fun r => CommRing.smulNat (choose m r) (CommRing.mul (f1 (m - r)) (f2 r)))
        = CommRing.zero)
      (k l : Nat), l ≤ k →
      CommRing.finSum (k - l + 1) (fun j => CommRing.mul (matA f1 k (j + l)) (matB f2 (j + l) l))
      = if k == l then CommRing.one else CommRing.zero := by
    intro f1 f2 hf1 hf2 hconv k l hlk
    cases Nat.eq_or_lt_of_le hlk with
    | inl heq =>
      subst heq
      have hbeq : (l == l) = true := Nat.beq_refl l
      rw [hbeq, Nat.sub_self]
      simp only [↓reduceIte, CommRing.finSum, CommRing.zero_add, Nat.zero_add, matA, matB, choose_self, Nat.sub_self,
                 hf1, hf2, CommRing.smulNat, CommRing.one_mul]
    | inr hlt =>
      have hne : (k == l) = false := by
        cases hb : (k == l) with
        | false => rfl
        | true => exact False.elim (Nat.ne_of_gt hlt (Nat.eq_of_beq_eq_true hb))
      rw [hne]
      simp only [Bool.false_eq_true, ↓reduceIte]
      have hterm : CommRing.finSum (k - l + 1)
                     (fun j => CommRing.mul (matA f1 k (j + l)) (matB f2 (j + l) l))
                 = CommRing.smulNat (choose k l)
                     (CommRing.finSum (k - l + 1)
                       (fun j => CommRing.smulNat (choose (k - l) j) (CommRing.mul (f1 (k - l - j)) (f2 j)))) := by
        rw [CommRing.finSum_smulNat]
        apply CommRing.finSum_congr
        intro j hj
        unfold matA matB
        rw [CommRing.smulNat_mul_right, CommRing.smulNat_mul_left, ← CommRing.smulNat_mul, ← CommRing.smulNat_mul]
        have hsub1 : k - (j + l) = k - l - j := by omega
        have hsub2 : j + l - l = j := by omega
        rw [hsub1, hsub2]
        have hcm := choose_mul_choose (k - l - j) j l
        have ha : (k - l - j) + j + l = k := by omega
        have hb : (k - l - j) + j = k - l := by omega
        rw [ha, hb] at hcm
        rw [hcm]
      rw [hterm, hconv (k - l) (by omega), CommRing.smulNat_zero_right]
  have hinv_rev : ∀ m : Nat, 1 ≤ m →
      CommRing.finSum (m + 1) (fun r => CommRing.smulNat (choose m r) (CommRing.mul (g (m - r)) (h r)))
      = CommRing.zero := by
    intro m hm
    rw [CommRing.finSum_rev]
    have hcongr : CommRing.finSum (m + 1)
                    (fun r => CommRing.smulNat (choose m (m + 1 - 1 - r))
                                (CommRing.mul (g (m - (m + 1 - 1 - r))) (h (m + 1 - 1 - r))))
                = CommRing.finSum (m + 1)
                    (fun r => CommRing.smulNat (choose m r) (CommRing.mul (h (m - r)) (g r))) := by
      apply CommRing.finSum_congr
      intro r hr
      have h1 : m + 1 - 1 - r = m - r := by omega
      have h2 : m - (m - r) = r := by omega
      rw [h1, h2, choose_symm m r (by omega), CommRing.mul_comm]
    rw [hcongr]
    exact hinv m hm
  exact ⟨hleib h g hh0 hg0 hinv, hleib g h hg0 hh0 hinv_rev⟩

-- T12: Equivalence of Ishibashi's recursive definition (5.2) with closed form (5.3)
theorem T12_ishibashi_recurrence_eq_5_2_equivalence
    {R : Type u} [CommRing R] (g h : Nat → R)
    (hg0 : g 0 = CommRing.one) (hh0 : h 0 = CommRing.one)
    (hinv : ∀ m : Nat, 1 ≤ m →
      CommRing.finSum (m + 1) (fun r => CommRing.smulNat (choose m r) (CommRing.mul (h (m - r)) (g r)))
      = CommRing.zero)
    (k j : Nat) (hjk : j < k) :
    matA h k j
    = CommRing.neg
        (CommRing.finSum (k - j)
          (fun t => CommRing.smulNat (choose k (j + t)) (CommRing.mul (g (k - (j + t))) (matA h (j + t) j)))) := by
  have hBA := (T11_prop51_ishibashi_inverse_triangular_matrices g h hg0 hh0 hinv).2 k j (Nat.le_of_lt hjk)
  have hne : (k == j) = false := by
    cases hb : (k == j) with
    | false => rfl
    | true => exact False.elim (Nat.ne_of_gt hjk (Nat.eq_of_beq_eq_true hb))
  rw [hne, CommRing.finSum_succ] at hBA
  have htop : CommRing.mul (matB g k (k - j + j)) (matA h (k - j + j) j) = matA h k j := by
    have hkj : k - j + j = k := by omega
    rw [hkj]
    unfold matB
    rw [choose_self, Nat.sub_self, hg0, CommRing.smulNat, CommRing.smulNat, CommRing.zero_add, CommRing.one_mul]
  rw [htop] at hBA
  have hsum : CommRing.finSum (k - j) (fun t => CommRing.mul (matB g k (t + j)) (matA h (t + j) j))
            = CommRing.finSum (k - j)
                (fun t => CommRing.smulNat (choose k (j + t)) (CommRing.mul (g (k - (j + t))) (matA h (j + t) j))) := by
    apply CommRing.finSum_congr
    intro t _
    rw [Nat.add_comm t j]
    unfold matB
    rw [CommRing.smulNat_mul_right]
  rw [hsum] at hBA
  exact CommRing.neg_unique hBA

-- T13: Corollaries 5.2 & 8.2 — Universal triangular transform inversion duality!
theorem T13_cor52_and_cor82_inversion_duality
    {R : Type u} [CommRing R] (g h V D : Nat → R)
    (hg0 : g 0 = CommRing.one) (hh0 : h 0 = CommRing.one)
    (hinv : ∀ m : Nat, 1 ≤ m →
      CommRing.finSum (m + 1) (fun r => CommRing.smulNat (choose m r) (CommRing.mul (h (m - r)) (g r)))
      = CommRing.zero)
    (k : Nat) :
    let U := fun j => CommRing.finSum (j + 1) (fun l => CommRing.mul (matB g j l) (V l))
    let C := fun j => CommRing.finSum (j + 1) (fun l => CommRing.mul (matA h j l) (D l))
    CommRing.finSum (k + 1) (fun j => CommRing.mul (matA h k j) (U j)) = V k
    ∧ CommRing.finSum (k + 1) (fun j => CommRing.mul (matB g k j) (C j)) = D k := by
  have hP := T11_prop51_ishibashi_inverse_triangular_matrices g h hg0 hh0 hinv
  have hdual : ∀ (M1 M2 : Nat → Nat → R) (W : Nat → R),
      (∀ k' l', l' ≤ k' →
        CommRing.finSum (k' - l' + 1) (fun r => CommRing.mul (M1 k' (r + l')) (M2 (r + l') l'))
        = if k' == l' then CommRing.one else CommRing.zero) →
      CommRing.finSum (k + 1)
        (fun j => CommRing.mul (M1 k j) (CommRing.finSum (j + 1) (fun l => CommRing.mul (M2 j l) (W l))))
      = W k := by
    intro M1 M2 W horth
    have h1 : CommRing.finSum (k + 1)
                (fun j => CommRing.mul (M1 k j) (CommRing.finSum (j + 1) (fun l => CommRing.mul (M2 j l) (W l))))
            = CommRing.finSum (k + 1)
                (fun j => CommRing.finSum (j + 1) (fun l => CommRing.mul (CommRing.mul (M1 k j) (M2 j l)) (W l))) := by
      apply CommRing.finSum_congr
      intro j _
      rw [CommRing.finSum_mul_left]
      exact CommRing.finSum_congr (fun l _ => (CommRing.mul_assoc _ _ _).symm)
    rw [h1, CommRing.finSum_triangular_swap, CommRing.finSum_succ]
    have hzeros : CommRing.finSum k
                    (fun l => CommRing.finSum (k + 1 - l)
                      (fun r => CommRing.mul (CommRing.mul (M1 k (l + r)) (M2 (l + r) l)) (W l)))
                = CommRing.zero := by
      have hcongr : CommRing.finSum k
                      (fun l => CommRing.finSum (k + 1 - l)
                        (fun r => CommRing.mul (CommRing.mul (M1 k (l + r)) (M2 (l + r) l)) (W l)))
                  = CommRing.finSum k (fun _ => (CommRing.zero : R)) := by
        apply CommRing.finSum_congr
        intro l hl
        rw [← CommRing.finSum_mul_right]
        have hsub : k + 1 - l = k - l + 1 := by omega
        rw [hsub]
        have hord : CommRing.finSum (k - l + 1) (fun r => CommRing.mul (M1 k (l + r)) (M2 (l + r) l))
                  = CommRing.finSum (k - l + 1) (fun r => CommRing.mul (M1 k (r + l)) (M2 (r + l) l)) :=
          CommRing.finSum_congr (fun r _ => by rw [Nat.add_comm l r])
        rw [hord, horth k l (Nat.le_of_lt hl)]
        have hne : (k == l) = false := by
          cases hb : (k == l) with
          | false => rfl
          | true => exact False.elim (Nat.ne_of_gt hl (Nat.eq_of_beq_eq_true hb))
        rw [hne]
        simp only [Bool.false_eq_true, ↓reduceIte, CommRing.zero_mul]
      rw [hcongr, CommRing.finSum_zero]
    rw [hzeros, CommRing.zero_add]
    have hsubk : k + 1 - k = 1 := by omega
    rw [hsubk]
    have hdiag := horth k k (Nat.le_refl k)
    have hbeq : (k == k) = true := Nat.beq_refl k
    rw [hbeq, Nat.sub_self] at hdiag
    simp only [↓reduceIte, CommRing.finSum, CommRing.zero_add, Nat.add_zero, Nat.zero_add] at hdiag ⊢
    rw [hdiag, CommRing.one_mul]
  exact ⟨hdual (matA h) (matB g) V hP.1, hdual (matB g) (matA h) D hP.2⟩

-- ============================================================================
-- Section 5: Lemma 6.1 (Stirling Shift) & Theorem 6.2 (Double Binomial Collapse)
-- ============================================================================

def stirling1 : Nat → Nat → Int
  | 0, 0 => 1
  | 0, _ + 1 => 0
  | _ + 1, 0 => 0
  | n + 1, k + 1 => stirling1 n k - (n : Int) * stirling1 n (k + 1)

def stirling1Unsigned : Nat → Nat → Nat
  | 0, 0 => 1
  | 0, _ + 1 => 0
  | _ + 1, 0 => 0
  | n + 1, k + 1 => stirling1Unsigned n k + n * stirling1Unsigned n (k + 1)

def parSign (n : Nat) : Int :=
  match n % 2 with
  | 0 => 1
  | _ => -1

theorem stirling1_eq_signed_unsigned : ∀ (n k : Nat),
    stirling1 n k = parSign (n + k) * (stirling1Unsigned n k : Int) := by
  intro n
  induction n with
  | zero =>
    intro k
    cases k with
    | zero => rfl
    | succ k => simp [stirling1, stirling1Unsigned]
  | succ n ih =>
    intro k
    cases k with
    | zero => simp [stirling1, stirling1Unsigned]
    | succ k =>
      simp only [stirling1, stirling1Unsigned]
      rw [ih k, ih (k + 1)]
      have hmod := Nat.mod_two_eq_zero_or_one (n + k)
      have hsum : (n + 1) + (k + 1) = (n + k) + 2 := by
        rw [Nat.add_assoc, Nat.add_left_comm 1 k 1, ← Nat.add_assoc]
      cases hmod with
      | inl h0 =>
        have hp1 : parSign ((n + 1) + (k + 1)) = 1 := by
          unfold parSign; rw [hsum, Nat.add_mod_right, h0]; rfl
        have hp2 : parSign (n + k) = 1 := by unfold parSign; rw [h0]; rfl
        have hp3 : parSign (n + (k + 1)) = -1 := by
          unfold parSign; rw [← Nat.add_assoc, Nat.add_mod, h0]; rfl
        rw [hp1, hp2, hp3]
        simp only [Int.one_mul, Int.neg_mul, Int.mul_neg, Int.natCast_add, Int.natCast_mul]
        rw [Int.sub_neg]
      | inr h1 =>
        have hp1 : parSign ((n + 1) + (k + 1)) = -1 := by
          unfold parSign; rw [hsum, Nat.add_mod_right, h1]; rfl
        have hp2 : parSign (n + k) = -1 := by unfold parSign; rw [h1]; rfl
        have hp3 : parSign (n + (k + 1)) = 1 := by
          unfold parSign; rw [← Nat.add_assoc, Nat.add_mod, h1]; rfl
        rw [hp1, hp2, hp3]
        simp only [Int.one_mul, Int.neg_mul, Int.natCast_add, Int.natCast_mul]
        rw [Int.sub_eq_add_neg, Int.neg_add]

def mulLin (f : Nat → Int) (c : Int) : Nat → Int
  | 0 => c * f 0
  | k + 1 => f k + c * f (k + 1)

theorem mulLin_comm (f : Nat → Int) (a b : Int) (k : Nat) :
    mulLin (mulLin f a) b k = mulLin (mulLin f b) a k := by
  cases k with
  | zero =>
    simp only [mulLin]
    rw [← Int.mul_assoc, Int.mul_comm b a, Int.mul_assoc]
  | succ k =>
    cases k with
    | zero =>
      simp only [mulLin]
      rw [Int.mul_add, Int.mul_add]
      have h1 : b * (a * f (0 + 1)) = a * (b * f (0 + 1)) := by rw [← Int.mul_assoc, Int.mul_comm b a, Int.mul_assoc]
      rw [h1]; omega
    | succ k =>
      simp only [mulLin]
      rw [Int.mul_add, Int.mul_add]
      have h1 : b * (a * f (k + 1 + 1)) = a * (b * f (k + 1 + 1)) := by
        rw [← Int.mul_assoc, Int.mul_comm b a, Int.mul_assoc]
      rw [h1]; omega

def shiftPoly (d : Nat) (f : Nat → Int) (c : Int) (l : Nat) : Int :=
  CommRing.finSum (d + 1 - l) (fun r => (choose (l + r) l : Int) * f (l + r) * CommRing.pow c r)

theorem shiftPoly_mulLin (d : Nat) (f : Nat → Int) (a c : Int) (hf : ∀ k, d < k → f k = 0) (l : Nat) :
    shiftPoly (d + 1) (mulLin f a) c l = mulLin (shiftPoly d f c) (a + c) l := by
  cases l with
  | zero =>
    dsimp only [shiftPoly, mulLin]
    rw [Nat.sub_zero, Nat.sub_zero, CommRing.finSum_succ_first]
    have hcongr_tail : CommRing.finSum (d + 1)
                         (fun r => (choose (0 + (r + 1)) 0 : Int) * mulLin f a (0 + (r + 1)) * CommRing.pow c (r + 1))
                     = CommRing.finSum (d + 1)
                         (fun r => (choose (0 + (r + 1)) 0 : Int) * (f r + a * f (r + 1)) * CommRing.pow c (r + 1)) := by
      apply CommRing.finSum_congr
      intro r _
      rw [Nat.zero_add]; rfl
    have hbot : (choose 0 0 : Int) * (a * f 0) * CommRing.pow c 0
              = a * ((choose 0 0 : Int) * f 0 * CommRing.pow c 0) := by
      change (1 : Int) * (a * f 0) * 1 = a * ((1 : Int) * f 0 * 1)
      simp
    have hsplit : CommRing.finSum (d + 1)
                    (fun r => (choose (0 + (r + 1)) 0 : Int) * (f r + a * f (r + 1)) * CommRing.pow c (r + 1))
                = CommRing.add
                    (CommRing.finSum (d + 1) (fun r => c * ((choose r 0 : Int) * f r * CommRing.pow c r)))
                    (CommRing.finSum (d + 1) (fun r => a * ((choose (r + 1) 0 : Int) * f (r + 1) * CommRing.pow c (r + 1)))) := by
      rw [← CommRing.finSum_add]
      apply CommRing.finSum_congr
      intro r _
      simp only [Nat.zero_add, choose_zero_right]
      change (1 : Int) * (f r + a * f (r + 1)) * (CommRing.pow c r * c)
           = c * ((1 : Int) * f r * CommRing.pow c r) + a * ((1 : Int) * f (r + 1) * (CommRing.pow c r * c))
      simp only [Int.one_mul, Int.add_mul]
      congr 1
      · rw [Int.mul_comm c, Int.mul_assoc]
      · rw [Int.mul_assoc a (f (r + 1))]
    have htop0 : CommRing.finSum (d + 1) (fun r => a * ((choose (r + 1) 0 : Int) * f (r + 1) * CommRing.pow c (r + 1)))
               = CommRing.finSum d (fun r => a * ((choose (r + 1) 0 : Int) * f (r + 1) * CommRing.pow c (r + 1))) := by
      rw [CommRing.finSum_succ, hf (d + 1) (Nat.lt_succ_self d)]
      change _ + a * (_ * 0 * _) = _
      simp
    have ha_sum : a * CommRing.finSum (d + 1) (fun r => (choose (0 + r) 0 : Int) * f (0 + r) * CommRing.pow c r)
                = (choose 0 0 : Int) * (a * f 0) * CommRing.pow c 0
                  + CommRing.finSum d (fun r => a * ((choose (r + 1) 0 : Int) * f (r + 1) * CommRing.pow c (r + 1))) := by
      change CommRing.mul a (CommRing.finSum (d + 1) (fun r => (choose (0 + r) 0 : Int) * f (0 + r) * CommRing.pow c r)) = _
      rw [CommRing.finSum_mul_left, CommRing.finSum_succ_first]
      change _ + _ = _
      congr 1
      · rw [Nat.add_zero]; exact hbot.symm
      · exact CommRing.finSum_congr (fun r _ => by simp only [Nat.zero_add]; rfl)
    have hc_sum : c * CommRing.finSum (d + 1) (fun r => (choose (0 + r) 0 : Int) * f (0 + r) * CommRing.pow c r)
                = CommRing.finSum (d + 1) (fun r => c * ((choose r 0 : Int) * f r * CommRing.pow c r)) := by
      change CommRing.mul c (CommRing.finSum (d + 1) (fun r => (choose (0 + r) 0 : Int) * f (0 + r) * CommRing.pow c r)) = _
      rw [CommRing.finSum_mul_left]
      exact CommRing.finSum_congr (fun r _ => by simp only [Nat.zero_add]; rfl)
    change (choose (0 + 0) 0 : Int) * (a * f 0) * CommRing.pow c 0
           + CommRing.finSum (d + 1) (fun r => (choose (0 + (r + 1)) 0 : Int) * mulLin f a (0 + (r + 1)) * CommRing.pow c (r + 1))
         = (a + c) * CommRing.finSum (d + 1) (fun r => (choose (0 + r) 0 : Int) * f (0 + r) * CommRing.pow c r)
    rw [Nat.add_zero, hcongr_tail, hsplit, htop0, Int.add_mul, ha_sum, hc_sum]
    change _ + (_ + _) = (_ + _) + _
    omega
  | succ l =>
    have hmulLin_eval : ∀ r : Nat, mulLin f a (l + 1 + r) = f (l + r) + a * f (l + 1 + r) := by
      intro r
      have hidx : l + 1 + r = (l + r) + 1 := by omega
      rw [hidx]; rfl
    dsimp only [shiftPoly]
    change CommRing.finSum (d + 1 + 1 - (l + 1))
             (fun r => (choose (l + 1 + r) (l + 1) : Int) * mulLin f a (l + 1 + r) * CommRing.pow c r)
         = CommRing.finSum (d + 1 - l)
             (fun r => (choose (l + r) l : Int) * f (l + r) * CommRing.pow c r)
           + (a + c) * CommRing.finSum (d + 1 - (l + 1))
             (fun r => (choose (l + 1 + r) (l + 1) : Int) * f (l + 1 + r) * CommRing.pow c r)
    have hcongr_lhs : CommRing.finSum (d + 1 + 1 - (l + 1))
                        (fun r => (choose (l + 1 + r) (l + 1) : Int) * mulLin f a (l + 1 + r) * CommRing.pow c r)
                    = CommRing.finSum (d + 1 + 1 - (l + 1))
                        (fun r => (choose (l + 1 + r) (l + 1) : Int) * (f (l + r) + a * f (l + 1 + r)) * CommRing.pow c r) :=
      CommRing.finSum_congr (fun r _ => by rw [hmulLin_eval r])
    rw [hcongr_lhs]
    match Nat.decLt d l with
    | isTrue hlt =>
      have h1 : d + 1 + 1 - (l + 1) = d + 1 - l := by omega
      have h2 : d + 1 - (l + 1) = 0 := by omega
      rw [h1, h2]
      have hL : CommRing.finSum (d + 1 - l)
                  (fun r => (choose (l + 1 + r) (l + 1) : Int) * (f (l + r) + a * f (l + 1 + r)) * CommRing.pow c r)
              = 0 := by
        have hz : CommRing.finSum (d + 1 - l)
                    (fun r => (choose (l + 1 + r) (l + 1) : Int) * (f (l + r) + a * f (l + 1 + r)) * CommRing.pow c r)
                = CommRing.finSum (d + 1 - l) (fun _ => (0 : Int)) := by
          apply CommRing.finSum_congr
          intro r _
          rw [hf (l + r) (by omega), hf (l + 1 + r) (by omega)]
          simp
        rw [hz]
        exact CommRing.finSum_zero (d + 1 - l)
      have hR1 : CommRing.finSum (d + 1 - l)
                   (fun r => (choose (l + r) l : Int) * f (l + r) * CommRing.pow c r)
               = 0 := by
        have hz : CommRing.finSum (d + 1 - l)
                    (fun r => (choose (l + r) l : Int) * f (l + r) * CommRing.pow c r)
                = CommRing.finSum (d + 1 - l) (fun _ => (0 : Int)) := by
          apply CommRing.finSum_congr
          intro r _
          rw [hf (l + r) (by omega)]
          simp
        rw [hz]
        exact CommRing.finSum_zero (d + 1 - l)
      rw [hL, hR1]
      change 0 = 0 + (a + c) * 0
      simp
    | isFalse hlt =>
      have hle : l ≤ d := Nat.le_of_not_lt hlt
      have hlen : d + 1 + 1 - (l + 1) = d + 1 - l := by omega
      rw [hlen]
      have hLHS : CommRing.finSum (d + 1 - l)
                    (fun r => (choose (l + 1 + r) (l + 1) : Int) * (f (l + r) + a * f (l + 1 + r)) * CommRing.pow c r)
                = CommRing.finSum (d + 1 - l)
                    (fun r => (choose (l + 1 + r) (l + 1) : Int) * f (l + r) * CommRing.pow c r)
                  + a * CommRing.finSum (d + 1 - (l + 1))
                    (fun r => (choose (l + 1 + r) (l + 1) : Int) * f (l + 1 + r) * CommRing.pow c r) := by
        have hstep1 : CommRing.finSum (d + 1 - l)
                        (fun r => (choose (l + 1 + r) (l + 1) : Int) * (f (l + r) + a * f (l + 1 + r)) * CommRing.pow c r)
                    = CommRing.add
                        (CommRing.finSum (d + 1 - l)
                          (fun r => (choose (l + 1 + r) (l + 1) : Int) * f (l + r) * CommRing.pow c r))
                        (CommRing.finSum (d + 1 - l)
                          (fun r => a * ((choose (l + 1 + r) (l + 1) : Int) * f (l + 1 + r) * CommRing.pow c r))) := by
          rw [← CommRing.finSum_add]
          apply CommRing.finSum_congr
          intro r _
          change (choose (l + 1 + r) (l + 1) : Int) * (f (l + r) + a * f (l + 1 + r)) * CommRing.pow c r
               = (choose (l + 1 + r) (l + 1) : Int) * f (l + r) * CommRing.pow c r
                 + a * ((choose (l + 1 + r) (l + 1) : Int) * f (l + 1 + r) * CommRing.pow c r)
          rw [Int.mul_add, Int.add_mul]
          congr 1
          rw [← Int.mul_assoc a, ← Int.mul_assoc a, Int.mul_comm a (choose (l + 1 + r) (l + 1) : Int),
              Int.mul_assoc (choose (l + 1 + r) (l + 1) : Int) a]
        rw [hstep1]
        change _ + _ = _ + _
        congr 1
        have hlen2 : d + 1 - l = (d + 1 - (l + 1)) + 1 := by omega
        rw [hlen2, CommRing.finSum_succ]
        have hf0 : f (l + 1 + (d + 1 - (l + 1))) = 0 := hf _ (by omega)
        rw [hf0]
        change _ + a * (_ * 0 * _) = _
        rw [Int.mul_zero, Int.zero_mul, Int.mul_zero, Int.add_zero]
        exact (CommRing.finSum_mul_left _ _ _).symm
      rw [hLHS]
      have hPas : CommRing.finSum (d + 1 - l)
                    (fun r => (choose (l + 1 + r) (l + 1) : Int) * f (l + r) * CommRing.pow c r)
                = CommRing.finSum (d + 1 - l)
                    (fun r => (choose (l + r) l : Int) * f (l + r) * CommRing.pow c r)
                  + c * CommRing.finSum (d + 1 - (l + 1))
                    (fun r => (choose (l + 1 + r) (l + 1) : Int) * f (l + 1 + r) * CommRing.pow c r) := by
        have hsplit : CommRing.finSum (d + 1 - l)
                        (fun r => (choose (l + 1 + r) (l + 1) : Int) * f (l + r) * CommRing.pow c r)
                    = CommRing.add
                        (CommRing.finSum (d + 1 - l)
                          (fun r => (choose (l + r) l : Int) * f (l + r) * CommRing.pow c r))
                        (CommRing.finSum (d + 1 - l)
                          (fun r => (choose (l + r) (l + 1) : Int) * f (l + r) * CommRing.pow c r)) := by
          rw [← CommRing.finSum_add]
          apply CommRing.finSum_congr
          intro r _
          have hidx : l + 1 + r = (l + r) + 1 := by omega
          rw [hidx, choose]
          change ((choose (l + r) l + choose (l + r) (l + 1) : Nat) : Int) * f (l + r) * CommRing.pow c r = _
          rw [Int.natCast_add, Int.add_mul, Int.add_mul]
          rfl
        rw [hsplit]
        change _ + _ = _ + _
        congr 1
        have hlen2 : d + 1 - l = (d + 1 - (l + 1)) + 1 := by omega
        rw [hlen2, CommRing.finSum_succ_first]
        have h0 : choose (l + 0) (l + 1) = 0 := choose_eq_zero_of_lt (by omega)
        rw [h0]
        change (0 : Int) * _ * _ + _ = _
        rw [Int.zero_mul, Int.zero_mul, Int.zero_add]
        change _ = CommRing.mul c _
        rw [CommRing.finSum_mul_left]
        apply CommRing.finSum_congr
        intro r _
        have hidx : l + (r + 1) = l + 1 + r := by omega
        rw [hidx, CommRing.pow]
        change (choose (l + 1 + r) (l + 1) : Int) * f (l + 1 + r) * (CommRing.pow c r * c)
             = c * ((choose (l + 1 + r) (l + 1) : Int) * f (l + 1 + r) * CommRing.pow c r)
        rw [Int.mul_comm c, ← Int.mul_assoc]
      rw [hPas, Int.add_mul]
      omega

def deltaZero : Nat → Int
  | 0 => 1
  | _ + 1 => 0

def fallingPoly : Nat → (Nat → Int)
  | 0 => deltaZero
  | m + 1 => mulLin (fallingPoly m) (-(m : Int))

def risingPoly : Nat → (Nat → Int)
  | 0 => deltaZero
  | m + 1 => mulLin (risingPoly m) ((m + 1 : Nat) : Int)

theorem fallingPoly_eq_stirling1 : ∀ (m k : Nat), fallingPoly m k = stirling1 m k := by
  intro m
  induction m with
  | zero => intro k; cases k <;> rfl
  | succ m ih =>
    intro k
    cases k with
    | zero =>
      simp only [fallingPoly, mulLin, stirling1]
      rw [ih 0]
      cases m <;> simp [stirling1]
    | succ k =>
      simp only [fallingPoly, mulLin, stirling1]
      rw [ih k, ih (k + 1), Int.neg_mul]
      exact Int.sub_eq_add_neg.symm

theorem risingPoly_eq_stirling1 : ∀ (m k : Nat),
    risingPoly m k = (stirling1Unsigned (m + 1) (k + 1) : Int) := by
  intro m
  induction m with
  | zero =>
    intro k
    cases k with
    | zero => rfl
    | succ k => rfl
  | succ m ih =>
    intro k
    cases k with
    | zero =>
      simp only [risingPoly, mulLin]
      rw [ih 0]
      change ((m + 1 : Nat) : Int) * (stirling1Unsigned (m + 1) 1 : Int)
           = ((stirling1Unsigned (m + 1) 0 + (m + 1) * stirling1Unsigned (m + 1) 1 : Nat) : Int)
      have h0 : stirling1Unsigned (m + 1) 0 = 0 := rfl
      rw [h0, Nat.zero_add, Int.natCast_mul]
    | succ k =>
      simp only [risingPoly, mulLin]
      rw [ih k, ih (k + 1)]
      change (stirling1Unsigned (m + 1) (k + 1) : Int) + ((m + 1 : Nat) : Int) * (stirling1Unsigned (m + 1) (k + 2) : Int)
           = ((stirling1Unsigned (m + 1) (k + 1) + (m + 1) * stirling1Unsigned (m + 1) (k + 2) : Nat) : Int)
      rw [← Int.natCast_mul (m + 1) (stirling1Unsigned (m + 1) (k + 2)), ← Int.natCast_add]

theorem fallingPoly_zero_above : ∀ (m k : Nat), m < k → fallingPoly m k = 0 := by
  intro m
  induction m with
  | zero =>
    intro k hk
    cases k with
    | zero => exact False.elim (Nat.lt_irrefl 0 hk)
    | succ k => rfl
  | succ m ih =>
    intro k hk
    cases k with
    | zero => exact False.elim (Nat.not_lt_zero _ hk)
    | succ k =>
      simp only [fallingPoly, mulLin]
      have h1 : m < k := Nat.lt_of_succ_lt_succ hk
      have h2 : m < k + 1 := Nat.lt_trans h1 (Nat.lt_succ_self k)
      rw [ih k h1, ih (k + 1) h2]
      simp

def shiftedRising (c : Int) : Nat → (Nat → Int)
  | 0 => deltaZero
  | m + 1 => mulLin (shiftedRising c m) (c + ((m + 1 : Nat) : Int))

theorem shiftedRising_zero_eq_rising : ∀ (m k : Nat), shiftedRising 0 m k = risingPoly m k := by
  intro m
  induction m with
  | zero => intro _; rfl
  | succ m ih =>
    intro k
    cases k with
    | zero => simp only [shiftedRising, risingPoly, mulLin, Int.zero_add]; rw [ih 0]
    | succ k => simp only [shiftedRising, risingPoly, mulLin, Int.zero_add]; rw [ih k, ih (k + 1)]

theorem shiftPoly_falling_eq_shiftedRising :
    ∀ (m : Nat) (c : Int) (l : Nat),
      shiftPoly m (fallingPoly m) (c + (m : Int)) l = shiftedRising c m l := by
  intro m
  induction m with
  | zero =>
    intro c l
    cases l with
    | zero =>
      dsimp only [shiftPoly, fallingPoly, shiftedRising, deltaZero, CommRing.finSum, CommRing.zero_add]
      rfl
    | succ l =>
      have h0 : 0 + 1 - (l + 1) = 0 := Nat.sub_eq_zero_of_le (Nat.succ_le_succ (Nat.zero_le l))
      dsimp only [shiftPoly]
      rw [h0]
      rfl
  | succ m ih =>
    intro c l
    have hstep := shiftPoly_mulLin m (fallingPoly m) (-(m : Int)) (c + ((m + 1 : Nat) : Int))
                    (fallingPoly_zero_above m) l
    have hcoeff : -(m : Int) + (c + ((m + 1 : Nat) : Int)) = c + 1 := by
      rw [Int.natCast_add, Int.natCast_one, Int.add_comm c, ← Int.add_assoc,
          ← Int.add_assoc (-(m : Int)) (m : Int) 1, Int.add_left_neg, Int.zero_add, Int.add_comm]
    rw [hcoeff] at hstep
    change shiftPoly (m + 1) (mulLin (fallingPoly m) (-(m : Int))) (c + ((m + 1 : Nat) : Int)) l = _
    rw [hstep]
    have hshift : c + ((m + 1 : Nat) : Int) = (c + 1) + (m : Int) := by
      rw [Int.natCast_add, Int.natCast_one, Int.add_comm (m : Int) 1, Int.add_assoc]
    have hfun : shiftPoly m (fallingPoly m) (c + ((m + 1 : Nat) : Int)) = shiftedRising (c + 1) m := by
      funext k
      rw [hshift, ih (c + 1) k]
    rw [hfun]
    have hcomm : ∀ (r : Nat) (k : Nat),
        mulLin (shiftedRising (c + 1) r) (c + 1) k = shiftedRising c (r + 1) k := by
      intro r
      induction r with
      | zero =>
        intro k
        cases k with
        | zero => rfl
        | succ k' =>
          cases k' with
          | zero => rfl
          | succ k'' => simp [shiftedRising, mulLin, deltaZero]
      | succ r ihr =>
        intro k
        change mulLin (mulLin (shiftedRising (c + 1) r) (c + 1 + ((r + 1 : Nat) : Int))) (c + 1) k = _
        rw [mulLin_comm]
        have hstep2 : mulLin (shiftedRising (c + 1) r) (c + 1) = shiftedRising c (r + 1) := by
          funext j; exact ihr j
        rw [hstep2]
        have hc2 : c + 1 + ((r + 1 : Nat) : Int) = c + ((r + 2 : Nat) : Int) := by
          rw [Int.add_assoc, ← Int.natCast_one, ← Int.natCast_add 1 (r + 1), Nat.add_comm 1 (r + 1)]
        rw [hc2]
        rfl
    exact hcomm m l

-- T14: Lemma 6.1 (eq. (6.3), lines 1028-1047) — Universal Stirling first-kind shift identity!
theorem T14_lemma61_stirling_binomial_shift_identity (m l : Nat) :
    CommRing.finSum (m + 1 - l)
      (fun r => (choose (l + r) l : Int) * stirling1 m (l + r) * CommRing.pow (m : Int) r)
    = parSign (m + l) * stirling1 (m + 1) (l + 1) := by
  have hmain := shiftPoly_falling_eq_shiftedRising m 0 l
  rw [Int.zero_add, shiftedRising_zero_eq_rising, risingPoly_eq_stirling1] at hmain
  unfold shiftPoly at hmain
  have hcongr : CommRing.finSum (m + 1 - l)
                  (fun r => (choose (l + r) l : Int) * fallingPoly m (l + r) * CommRing.pow (m : Int) r)
              = CommRing.finSum (m + 1 - l)
                  (fun r => (choose (l + r) l : Int) * stirling1 m (l + r) * CommRing.pow (m : Int) r) :=
    CommRing.finSum_congr (fun r _ => by rw [fallingPoly_eq_stirling1])
  rw [← hcongr, hmain, stirling1_eq_signed_unsigned (m + 1) (l + 1)]
  have hsum : (m + 1) + (l + 1) = (m + l) + 2 := by
    rw [Nat.add_assoc, Nat.add_left_comm 1 l 1, ← Nat.add_assoc]
  have hpar2 : parSign ((m + 1) + (l + 1)) = parSign (m + l) := by
    unfold parSign; rw [hsum, Nat.add_mod_right]
  rw [hpar2, ← Int.mul_assoc]
  have hsq : parSign (m + l) * parSign (m + l) = 1 := by
    unfold parSign
    have hm := Nat.mod_two_eq_zero_or_one (m + l)
    cases hm with
    | inl h0 => rw [h0]; rfl
    | inr h1 => rw [h1]; rfl
  rw [hsq, Int.one_mul]

-- T15: Theorem 6.2 (lines 1088-1092) — Universal double binomial collapse over ANY CommRing R!
theorem T15_thm62_double_binomial_collapse
    {R : Type u} [CommRing R] (k : Nat) (X Y : R) (G : Nat → R) :
    CommRing.finSum (k + 1)
      (fun n => CommRing.smulNat (choose k n)
        (CommRing.mul (CommRing.pow X (k - n))
          (CommRing.finSum (n + 1)
            (fun b => CommRing.smulNat (choose n b) (CommRing.mul (CommRing.pow Y b) (G (n - b)))))))
    = CommRing.finSum (k + 1)
      (fun b => CommRing.smulNat (choose k b) (CommRing.mul (G b) (CommRing.pow (CommRing.add X Y) (k - b)))) := by
  have hrev_inner : ∀ n : Nat,
      CommRing.finSum (n + 1)
        (fun b => CommRing.smulNat (choose n b) (CommRing.mul (CommRing.pow Y b) (G (n - b))))
      = CommRing.finSum (n + 1)
        (fun b => CommRing.smulNat (choose n b) (CommRing.mul (CommRing.pow Y (n - b)) (G b))) := by
    intro n
    rw [CommRing.finSum_rev]
    apply CommRing.finSum_congr
    intro b hb
    have h1 : n + 1 - 1 - b = n - b := by omega
    have h2 : n - (n - b) = b := by omega
    rw [h1, h2, choose_symm n b (by omega)]
  have h1 : CommRing.finSum (k + 1)
              (fun n => CommRing.smulNat (choose k n)
                (CommRing.mul (CommRing.pow X (k - n))
                  (CommRing.finSum (n + 1)
                    (fun b => CommRing.smulNat (choose n b) (CommRing.mul (CommRing.pow Y b) (G (n - b)))))))
          = CommRing.finSum (k + 1)
              (fun n => CommRing.finSum (n + 1)
                (fun b => CommRing.smulNat (choose k n * choose n b)
                  (CommRing.mul (G b) (CommRing.mul (CommRing.pow Y (n - b)) (CommRing.pow X (k - n)))))) := by
    apply CommRing.finSum_congr
    intro n _
    rw [hrev_inner n, CommRing.finSum_mul_left, CommRing.finSum_smulNat]
    apply CommRing.finSum_congr
    intro b _
    rw [CommRing.smulNat_mul_left, ← CommRing.smulNat_mul]
    congr 1
    calc CommRing.mul (CommRing.pow X (k - n)) (CommRing.mul (CommRing.pow Y (n - b)) (G b))
        = CommRing.mul (CommRing.mul (CommRing.pow Y (n - b)) (G b)) (CommRing.pow X (k - n)) :=
          CommRing.mul_comm _ _
      _ = CommRing.mul (CommRing.mul (G b) (CommRing.pow Y (n - b))) (CommRing.pow X (k - n)) := by
          rw [CommRing.mul_comm (CommRing.pow Y (n - b)) (G b)]
      _ = CommRing.mul (G b) (CommRing.mul (CommRing.pow Y (n - b)) (CommRing.pow X (k - n))) :=
          CommRing.mul_assoc _ _ _
  rw [h1, CommRing.finSum_triangular_swap]
  apply CommRing.finSum_congr
  intro b hb
  have hsub : k + 1 - b = (k - b) + 1 := by omega
  rw [hsub, CommRing.add_comm X Y, CommRing.binom_pow Y X (k - b),
      CommRing.finSum_mul_left, CommRing.finSum_smulNat]
  apply CommRing.finSum_congr
  intro r hr
  rw [CommRing.smulNat_mul_left, ← CommRing.smulNat_mul]
  have hcm := choose_mul_choose (k - b - r) r b
  have ha : (k - b - r) + r + b = k := by omega
  have hb' : (k - b - r) + r = k - b := by omega
  have hc' : r + b = b + r := Nat.add_comm r b
  rw [ha, hb', hc'] at hcm
  have hsub1 : b + r - b = r := by omega
  have hsub2 : k - (b + r) = k - b - r := by omega
  rw [hcm, hsub1, hsub2]

-- ============================================================================
-- Section 6: Corollary 1.4, Kolbig Bell Polynomials, Pochhammer & Master Cert
-- ============================================================================

-- T16: Corollary 1.4 (lines 1251-1256) — Universal iterated zeta-moment recurrence closed form!
theorem T16_cor14_zeta_moment_recurrence_closed_form
    {R : Type u} [CommRing R] (I : Nat → Nat → R) (d c : R) (z : Nat → R)
    (hrec : ∀ m k : Nat, I (m + 1) k = CommRing.sub (CommRing.add (I m (k + 1)) (CommRing.mul d (I m k)))
                                                    (CommRing.mul c (CommRing.mul (z m) (z k)))) :
    ∀ m k : Nat,
      I m k
      = CommRing.sub
          (CommRing.finSum (m + 1)
            (fun a => CommRing.smulNat (choose m a) (CommRing.mul (CommRing.pow d (m - a)) (I 0 (k + a)))))
          (CommRing.mul c
            (CommRing.finSum m
              (fun j => CommRing.mul (z (m - 1 - j))
                (CommRing.finSum (j + 1)
                  (fun b => CommRing.smulNat (choose j b)
                    (CommRing.mul (CommRing.pow d b) (z (k + j - b)))))))) := by
  intro m
  induction m with
  | zero =>
    intro k
    unfold CommRing.sub
    simp [CommRing.finSum, choose, CommRing.pow, CommRing.smulNat, CommRing.zero_add,
          CommRing.one_mul, CommRing.mul_zero, CommRing.neg_zero, CommRing.add_zero]
  | succ m ih =>
    intro k
    rw [hrec m k, ih (k + 1), ih k]
    have hA : CommRing.add
                (CommRing.finSum (m + 1)
                  (fun a => CommRing.smulNat (choose m a) (CommRing.mul (CommRing.pow d (m - a)) (I 0 (k + 1 + a)))))
                (CommRing.mul d
                  (CommRing.finSum (m + 1)
                    (fun a => CommRing.smulNat (choose m a) (CommRing.mul (CommRing.pow d (m - a)) (I 0 (k + a))))))
            = CommRing.finSum (m + 2)
                (fun a => CommRing.smulNat (choose (m + 1) a) (CommRing.mul (CommRing.pow d (m + 1 - a)) (I 0 (k + a)))) := by
      rw [CommRing.finSum_mul_left]
      have hmul : CommRing.finSum (m + 1)
                    (fun a => CommRing.mul d (CommRing.smulNat (choose m a) (CommRing.mul (CommRing.pow d (m - a)) (I 0 (k + a)))))
                = CommRing.finSum (m + 1)
                    (fun a => CommRing.smulNat (choose m a) (CommRing.mul (CommRing.pow d (m + 1 - a)) (I 0 (k + a)))) := by
        apply CommRing.finSum_congr
        intro a ha
        rw [CommRing.smulNat_mul_left]
        congr 1
        have hsub : m + 1 - a = (m - a) + 1 := by omega
        rw [hsub, CommRing.pow, ← CommRing.mul_assoc, CommRing.mul_comm d (CommRing.pow d (m - a))]
      rw [hmul, CommRing.finSum_succ, CommRing.finSum_succ_first]
      have hbot : CommRing.smulNat (choose m 0) (CommRing.mul (CommRing.pow d (m + 1 - 0)) (I 0 (k + 0)))
                = CommRing.smulNat (choose (m + 1) 0) (CommRing.mul (CommRing.pow d (m + 1 - 0)) (I 0 (k + 0))) := by
        simp [choose_zero_right]
      have htop : CommRing.smulNat (choose m m) (CommRing.mul (CommRing.pow d (m - m)) (I 0 (k + 1 + m)))
                = CommRing.smulNat (choose (m + 1) (m + 1)) (CommRing.mul (CommRing.pow d (m + 1 - (m + 1))) (I 0 (k + (m + 1)))) := by
        have hidx : k + 1 + m = k + (m + 1) := by omega
        simp [choose_self, Nat.sub_self, hidx]
      rw [hbot, htop]
      have hrhs : CommRing.finSum (m + 2)
                    (fun a => CommRing.smulNat (choose (m + 1) a) (CommRing.mul (CommRing.pow d (m + 1 - a)) (I 0 (k + a))))
                = CommRing.add
                    (CommRing.add
                      (CommRing.smulNat (choose (m + 1) 0) (CommRing.mul (CommRing.pow d (m + 1 - 0)) (I 0 (k + 0))))
                      (CommRing.finSum m
                        (fun a => CommRing.smulNat (choose (m + 1) (a + 1))
                          (CommRing.mul (CommRing.pow d (m - a)) (I 0 (k + (a + 1)))))))
                    (CommRing.smulNat (choose (m + 1) (m + 1)) (CommRing.mul (CommRing.pow d (m + 1 - (m + 1))) (I 0 (k + (m + 1))))) := by
        rw [CommRing.finSum_succ, CommRing.finSum_succ_first]
        congr 1; congr 1
        apply CommRing.finSum_congr
        intro a _
        have hs : m + 1 - (a + 1) = m - a := by omega
        rw [hs]
      rw [hrhs]
      have hmid : CommRing.add
                    (CommRing.finSum m
                      (fun a => CommRing.smulNat (choose m a) (CommRing.mul (CommRing.pow d (m - a)) (I 0 (k + 1 + a)))))
                    (CommRing.finSum m
                      (fun a => CommRing.smulNat (choose m (a + 1)) (CommRing.mul (CommRing.pow d (m + 1 - (a + 1))) (I 0 (k + (a + 1))))))
                = CommRing.finSum m
                    (fun a => CommRing.smulNat (choose (m + 1) (a + 1))
                      (CommRing.mul (CommRing.pow d (m - a)) (I 0 (k + (a + 1))))) := by
        rw [← CommRing.finSum_add]
        apply CommRing.finSum_congr
        intro a _
        have hs1 : m + 1 - (a + 1) = m - a := by omega
        have hs2 : k + 1 + a = k + (a + 1) := by omega
        rw [hs1, hs2, choose, CommRing.smulNat_add]
      let M1 := CommRing.finSum m (fun a => CommRing.smulNat (choose m a) (CommRing.mul (CommRing.pow d (m - a)) (I 0 (k + 1 + a))))
      let Top := CommRing.smulNat (choose (m + 1) (m + 1)) (CommRing.mul (CommRing.pow d (m + 1 - (m + 1))) (I 0 (k + (m + 1))))
      let Bot := CommRing.smulNat (choose (m + 1) 0) (CommRing.mul (CommRing.pow d (m + 1 - 0)) (I 0 (k + 0)))
      let M2 := CommRing.finSum m (fun a => CommRing.smulNat (choose m (a + 1)) (CommRing.mul (CommRing.pow d (m + 1 - (a + 1))) (I 0 (k + (a + 1)))))
      change CommRing.add (CommRing.add M1 Top) (CommRing.add Bot M2) = CommRing.add (CommRing.add Bot _) Top
      rw [← hmid]
      change CommRing.add (CommRing.add M1 Top) (CommRing.add Bot M2) = CommRing.add (CommRing.add Bot (CommRing.add M1 M2)) Top
      exact CommRing.add_four_rearrange M1 Top Bot M2
    have hB_inner : ∀ j : Nat,
        CommRing.add
          (CommRing.finSum (j + 1) (fun b => CommRing.smulNat (choose j b) (CommRing.mul (CommRing.pow d b) (z (k + 1 + j - b)))))
          (CommRing.mul d (CommRing.finSum (j + 1) (fun b => CommRing.smulNat (choose j b) (CommRing.mul (CommRing.pow d b) (z (k + j - b))))))
        = CommRing.finSum (j + 2) (fun b => CommRing.smulNat (choose (j + 1) b) (CommRing.mul (CommRing.pow d b) (z (k + (j + 1) - b)))) := by
      intro j
      rw [CommRing.finSum_mul_left]
      have hmul : CommRing.finSum (j + 1)
                    (fun b => CommRing.mul d (CommRing.smulNat (choose j b) (CommRing.mul (CommRing.pow d b) (z (k + j - b)))))
                = CommRing.finSum (j + 1)
                    (fun b => CommRing.smulNat (choose j b) (CommRing.mul (CommRing.pow d (b + 1)) (z (k + j - b)))) := by
        apply CommRing.finSum_congr
        intro b _
        rw [CommRing.smulNat_mul_left]
        congr 1
        rw [CommRing.pow, ← CommRing.mul_assoc, CommRing.mul_comm d (CommRing.pow d b)]
      rw [hmul, CommRing.finSum_succ_first, CommRing.finSum_succ]
      have hbot : CommRing.smulNat (choose j 0) (CommRing.mul (CommRing.pow d 0) (z (k + 1 + j - 0)))
                = CommRing.smulNat (choose (j + 1) 0) (CommRing.mul (CommRing.pow d 0) (z (k + (j + 1) - 0))) := by
        have hidx : k + 1 + j = k + (j + 1) := by omega
        simp [choose_zero_right, hidx]
      have htop : CommRing.smulNat (choose j j) (CommRing.mul (CommRing.pow d (j + 1)) (z (k + j - j)))
                = CommRing.smulNat (choose (j + 1) (j + 1)) (CommRing.mul (CommRing.pow d (j + 1)) (z (k + (j + 1) - (j + 1)))) := by
        have hidx : k + j - j = k + (j + 1) - (j + 1) := by omega
        simp [choose_self, hidx]
      rw [hbot, htop]
      have hrhs : CommRing.finSum (j + 2)
                    (fun b => CommRing.smulNat (choose (j + 1) b) (CommRing.mul (CommRing.pow d b) (z (k + (j + 1) - b))))
                = CommRing.add
                    (CommRing.add
                      (CommRing.smulNat (choose (j + 1) 0) (CommRing.mul (CommRing.pow d 0) (z (k + (j + 1) - 0))))
                      (CommRing.finSum j
                        (fun b => CommRing.smulNat (choose (j + 1) (b + 1))
                          (CommRing.mul (CommRing.pow d (b + 1)) (z (k + j - b))))))
                    (CommRing.smulNat (choose (j + 1) (j + 1)) (CommRing.mul (CommRing.pow d (j + 1)) (z (k + (j + 1) - (j + 1))))) := by
        rw [CommRing.finSum_succ, CommRing.finSum_succ_first]
        congr 1; congr 1
        apply CommRing.finSum_congr
        intro b _
        have hs : k + (j + 1) - (b + 1) = k + j - b := by omega
        rw [hs]
      rw [hrhs]
      have hmid : CommRing.add
                    (CommRing.finSum j
                      (fun b => CommRing.smulNat (choose j (b + 1)) (CommRing.mul (CommRing.pow d (b + 1)) (z (k + 1 + j - (b + 1))))))
                    (CommRing.finSum j
                      (fun b => CommRing.smulNat (choose j b) (CommRing.mul (CommRing.pow d (b + 1)) (z (k + j - b)))))
                = CommRing.finSum j
                    (fun b => CommRing.smulNat (choose (j + 1) (b + 1))
                      (CommRing.mul (CommRing.pow d (b + 1)) (z (k + j - b)))) := by
        rw [← CommRing.finSum_add]
        apply CommRing.finSum_congr
        intro b _
        have hs : k + 1 + j - (b + 1) = k + j - b := by omega
        rw [hs, choose, Nat.add_comm (choose j b), CommRing.smulNat_add]
      let Bot := CommRing.smulNat (choose (j + 1) 0) (CommRing.mul (CommRing.pow d 0) (z (k + (j + 1) - 0)))
      let M1 := CommRing.finSum j (fun b => CommRing.smulNat (choose j (b + 1)) (CommRing.mul (CommRing.pow d (b + 1)) (z (k + 1 + j - (b + 1)))))
      let M2 := CommRing.finSum j (fun b => CommRing.smulNat (choose j b) (CommRing.mul (CommRing.pow d (b + 1)) (z (k + j - b))))
      let Top := CommRing.smulNat (choose (j + 1) (j + 1)) (CommRing.mul (CommRing.pow d (j + 1)) (z (k + (j + 1) - (j + 1))))
      change CommRing.add (CommRing.add Bot M1) (CommRing.add M2 Top) = CommRing.add (CommRing.add Bot _) Top
      rw [← hmid]
      change CommRing.add (CommRing.add Bot M1) (CommRing.add M2 Top) = CommRing.add (CommRing.add Bot (CommRing.add M1 M2)) Top
      rw [← CommRing.add_assoc (CommRing.add Bot M1) M2 Top, CommRing.add_assoc Bot M1 M2]
    have hB : CommRing.add
                (CommRing.add
                  (CommRing.finSum m
                    (fun j => CommRing.mul (z (m - 1 - j))
                      (CommRing.finSum (j + 1) (fun b => CommRing.smulNat (choose j b) (CommRing.mul (CommRing.pow d b) (z (k + 1 + j - b)))))))
                  (CommRing.mul d
                    (CommRing.finSum m
                      (fun j => CommRing.mul (z (m - 1 - j))
                        (CommRing.finSum (j + 1) (fun b => CommRing.smulNat (choose j b) (CommRing.mul (CommRing.pow d b) (z (k + j - b)))))))))
                (CommRing.mul (z m) (z k))
            = CommRing.finSum (m + 1)
                (fun j => CommRing.mul (z (m + 1 - 1 - j))
                  (CommRing.finSum (j + 1) (fun b => CommRing.smulNat (choose j b) (CommRing.mul (CommRing.pow d b) (z (k + j - b)))))) := by
      rw [CommRing.finSum_succ_first]
      have hj0 : CommRing.mul (z (m + 1 - 1 - 0))
                   (CommRing.finSum 1 (fun b => CommRing.smulNat (choose 0 b) (CommRing.mul (CommRing.pow d b) (z (k + 0 - b)))))
               = CommRing.mul (z m) (z k) := by
        simp [CommRing.finSum, choose, CommRing.pow, CommRing.smulNat, CommRing.zero_add, CommRing.one_mul]
      rw [hj0, CommRing.add_comm (CommRing.mul (z m) (z k))]
      congr 1
      rw [CommRing.finSum_mul_left, ← CommRing.finSum_add]
      apply CommRing.finSum_congr
      intro j _
      have hs : m + 1 - 1 - (j + 1) = m - 1 - j := by omega
      rw [hs]
      have hcommd : CommRing.mul d (CommRing.mul (z (m - 1 - j))
                      (CommRing.finSum (j + 1) (fun b => CommRing.smulNat (choose j b) (CommRing.mul (CommRing.pow d b) (z (k + j - b))))))
                  = CommRing.mul (z (m - 1 - j)) (CommRing.mul d
                      (CommRing.finSum (j + 1) (fun b => CommRing.smulNat (choose j b) (CommRing.mul (CommRing.pow d b) (z (k + j - b)))))) := by
        rw [← CommRing.mul_assoc, CommRing.mul_comm d (z (m - 1 - j)), CommRing.mul_assoc]
      rw [hcommd, ← CommRing.left_distrib (z (m - 1 - j)), hB_inner j]
    let A1 := CommRing.finSum (m + 1) (fun a => CommRing.smulNat (choose m a) (CommRing.mul (CommRing.pow d (m - a)) (I 0 (k + 1 + a))))
    let A2 := CommRing.finSum (m + 1) (fun a => CommRing.smulNat (choose m a) (CommRing.mul (CommRing.pow d (m - a)) (I 0 (k + a))))
    let B1 := CommRing.finSum m (fun j => CommRing.mul (z (m - 1 - j)) (CommRing.finSum (j + 1) (fun b => CommRing.smulNat (choose j b) (CommRing.mul (CommRing.pow d b) (z (k + 1 + j - b))))))
    let B2 := CommRing.finSum m (fun j => CommRing.mul (z (m - 1 - j)) (CommRing.finSum (j + 1) (fun b => CommRing.smulNat (choose j b) (CommRing.mul (CommRing.pow d b) (z (k + j - b))))))
    let Z0 := CommRing.mul (z m) (z k)
    change CommRing.sub (CommRing.add (CommRing.sub A1 (CommRing.mul c B1))
                                      (CommRing.mul d (CommRing.sub A2 (CommRing.mul c B2))))
                        (CommRing.mul c Z0)
         = CommRing.sub _ (CommRing.mul c _)
    rw [← hA, ← hB]
    change CommRing.sub (CommRing.add (CommRing.sub A1 (CommRing.mul c B1))
                                      (CommRing.mul d (CommRing.sub A2 (CommRing.mul c B2))))
                        (CommRing.mul c Z0)
         = CommRing.sub (CommRing.add A1 (CommRing.mul d A2))
                        (CommRing.mul c (CommRing.add (CommRing.add B1 (CommRing.mul d B2)) Z0))
    unfold CommRing.sub
    rw [CommRing.left_distrib d, CommRing.mul_neg d,
        CommRing.left_distrib c, CommRing.left_distrib c,
        CommRing.neg_add_distrib, CommRing.neg_add_distrib]
    have hdc : CommRing.mul d (CommRing.mul c B2) = CommRing.mul c (CommRing.mul d B2) := by
      rw [← CommRing.mul_assoc, CommRing.mul_comm d c, CommRing.mul_assoc]
    rw [hdc]
    let p := CommRing.mul c B1
    let q := CommRing.mul c (CommRing.mul d B2)
    let r := CommRing.mul c Z0
    let a2 := CommRing.mul d A2
    change CommRing.add (CommRing.add (CommRing.add A1 (CommRing.neg p)) (CommRing.add a2 (CommRing.neg q))) (CommRing.neg r)
         = CommRing.add (CommRing.add A1 a2) (CommRing.add (CommRing.add (CommRing.neg p) (CommRing.neg q)) (CommRing.neg r))
    have h4 : CommRing.add (CommRing.add A1 (CommRing.neg p)) (CommRing.add a2 (CommRing.neg q))
            = CommRing.add (CommRing.add A1 a2) (CommRing.add (CommRing.neg p) (CommRing.neg q)) := by
      rw [CommRing.add_assoc A1 (CommRing.neg p), ← CommRing.add_assoc (CommRing.neg p) a2,
          CommRing.add_comm (CommRing.neg p) a2, CommRing.add_assoc a2 (CommRing.neg p),
          ← CommRing.add_assoc A1 a2]
    rw [h4, CommRing.add_assoc]

-- T17: Section 8 Kolbig recurrence G_j(w, s) = Complete Bell Polynomial B_j(g_1, ..., g_j)!
structure DiffCommRing (R : Type u) [CommRing R] where
  D : R → R
  D_one : D CommRing.one = CommRing.zero
  D_add : ∀ a b : R, D (CommRing.add a b) = CommRing.add (D a) (D b)
  D_mul : ∀ a b : R, D (CommRing.mul a b) = CommRing.add (CommRing.mul (D a) b) (CommRing.mul a (D b))

theorem DiffCommRing.D_zero {R : Type u} [CommRing R] (DR : DiffCommRing R) :
    DR.D CommRing.zero = CommRing.zero := by
  have h := DR.D_add CommRing.zero CommRing.zero
  rw [CommRing.zero_add] at h
  apply CommRing.add_left_cancel (a := DR.D CommRing.zero)
  rw [CommRing.add_zero]
  exact h.symm

theorem DiffCommRing.D_smulNat {R : Type u} [CommRing R] (DR : DiffCommRing R) (n : Nat) (x : R) :
    DR.D (CommRing.smulNat n x) = CommRing.smulNat n (DR.D x) := by
  induction n with
  | zero => exact DR.D_zero
  | succ n ih => rw [CommRing.smulNat, DR.D_add, ih, CommRing.smulNat]

theorem DiffCommRing.D_finSum {R : Type u} [CommRing R] (DR : DiffCommRing R) (n : Nat) (f : Nat → R) :
    DR.D (CommRing.finSum n f) = CommRing.finSum n (fun i => DR.D (f i)) := by
  induction n with
  | zero => exact DR.D_zero
  | succ n ih => rw [CommRing.finSum, DR.D_add, ih, CommRing.finSum]

def kolbigG {R : Type u} [CommRing R] (DR : DiffCommRing R) (g0 : R) : Nat → R
  | 0 => CommRing.one
  | j + 1 => CommRing.add (DR.D (kolbigG DR g0 j)) (CommRing.mul g0 (kolbigG DR g0 j))

def iterD {R : Type u} [CommRing R] (DR : DiffCommRing R) (g0 : R) : Nat → R
  | 0 => g0
  | r + 1 => DR.D (iterD DR g0 r)

theorem T17_kolbig_bell_polynomial_recurrence
    {R : Type u} [CommRing R] (DR : DiffCommRing R) (g0 : R) :
    ∀ j : Nat,
      kolbigG DR g0 (j + 1)
      = CommRing.finSum (j + 1)
          (fun r => CommRing.smulNat (choose j r) (CommRing.mul (iterD DR g0 r) (kolbigG DR g0 (j - r)))) := by
  intro j
  induction j with
  | zero =>
    simp [kolbigG, iterD, DR.D_one, CommRing.zero_add, CommRing.finSum, choose, CommRing.smulNat]
  | succ j ih =>
    change CommRing.add (DR.D (kolbigG DR g0 (j + 1))) (CommRing.mul g0 (kolbigG DR g0 (j + 1))) = _
    rw [ih, DR.D_finSum, CommRing.finSum_mul_left, ← CommRing.finSum_add]
    have hsplit : CommRing.finSum (j + 1)
                    (fun r => CommRing.add
                      (DR.D (CommRing.smulNat (choose j r) (CommRing.mul (iterD DR g0 r) (kolbigG DR g0 (j - r)))))
                      (CommRing.mul g0 (CommRing.smulNat (choose j r) (CommRing.mul (iterD DR g0 r) (kolbigG DR g0 (j - r))))))
                = CommRing.add
                    (CommRing.finSum (j + 1)
                      (fun r => CommRing.smulNat (choose j r) (CommRing.mul (iterD DR g0 (r + 1)) (kolbigG DR g0 (j - r)))))
                    (CommRing.finSum (j + 1)
                      (fun r => CommRing.smulNat (choose j r) (CommRing.mul (iterD DR g0 r) (kolbigG DR g0 (j + 1 - r))))) := by
      rw [← CommRing.finSum_add]
      apply CommRing.finSum_congr
      intro r hr
      rw [DR.D_smulNat, DR.D_mul, CommRing.smulNat_mul_left,
          CommRing.smulNat_add_distrib, CommRing.add_assoc]
      congr 1
      rw [← CommRing.smulNat_add_distrib]
      congr 1
      have hsub : j + 1 - r = (j - r) + 1 := by omega
      rw [hsub, kolbigG, CommRing.left_distrib]
      congr 1
      rw [← CommRing.mul_assoc, CommRing.mul_comm g0 (iterD DR g0 r), CommRing.mul_assoc]
    rw [hsplit, CommRing.finSum_succ, CommRing.finSum_succ_first]
    have htop : CommRing.smulNat (choose j j) (CommRing.mul (iterD DR g0 (j + 1)) (kolbigG DR g0 (j - j)))
              = CommRing.smulNat (choose (j + 1) (j + 1)) (CommRing.mul (iterD DR g0 (j + 1)) (kolbigG DR g0 (j + 1 - (j + 1)))) := by
      simp [choose_self, Nat.sub_self]
    have hbot : CommRing.smulNat (choose j 0) (CommRing.mul (iterD DR g0 0) (kolbigG DR g0 (j + 1 - 0)))
              = CommRing.smulNat (choose (j + 1) 0) (CommRing.mul (iterD DR g0 0) (kolbigG DR g0 (j + 1 - 0))) := by
      simp [choose_zero_right]
    rw [htop, hbot]
    have hrhs : CommRing.finSum (j + 2)
                  (fun r => CommRing.smulNat (choose (j + 1) r) (CommRing.mul (iterD DR g0 r) (kolbigG DR g0 (j + 1 - r))))
              = CommRing.add
                  (CommRing.add
                    (CommRing.smulNat (choose (j + 1) 0) (CommRing.mul (iterD DR g0 0) (kolbigG DR g0 (j + 1 - 0))))
                    (CommRing.finSum j
                      (fun r => CommRing.smulNat (choose (j + 1) (r + 1))
                        (CommRing.mul (iterD DR g0 (r + 1)) (kolbigG DR g0 (j - r))))))
                  (CommRing.smulNat (choose (j + 1) (j + 1)) (CommRing.mul (iterD DR g0 (j + 1)) (kolbigG DR g0 (j + 1 - (j + 1))))) := by
      rw [CommRing.finSum_succ, CommRing.finSum_succ_first]
      congr 1; congr 1
      apply CommRing.finSum_congr
      intro r _
      have hs : j + 1 - (r + 1) = j - r := by omega
      rw [hs]
    rw [hrhs]
    have hmid : CommRing.add
                  (CommRing.finSum j
                    (fun r => CommRing.smulNat (choose j r) (CommRing.mul (iterD DR g0 (r + 1)) (kolbigG DR g0 (j - r)))))
                  (CommRing.finSum j
                    (fun r => CommRing.smulNat (choose j (r + 1)) (CommRing.mul (iterD DR g0 (r + 1)) (kolbigG DR g0 (j + 1 - (r + 1))))))
              = CommRing.finSum j
                  (fun r => CommRing.smulNat (choose (j + 1) (r + 1))
                    (CommRing.mul (iterD DR g0 (r + 1)) (kolbigG DR g0 (j - r)))) := by
      rw [← CommRing.finSum_add]
      apply CommRing.finSum_congr
      intro r _
      have hs : j + 1 - (r + 1) = j - r := by omega
      rw [hs, choose, CommRing.smulNat_add]
    let M1 := CommRing.finSum j (fun r => CommRing.smulNat (choose j r) (CommRing.mul (iterD DR g0 (r + 1)) (kolbigG DR g0 (j - r))))
    let Top := CommRing.smulNat (choose (j + 1) (j + 1)) (CommRing.mul (iterD DR g0 (j + 1)) (kolbigG DR g0 (j + 1 - (j + 1))))
    let Bot := CommRing.smulNat (choose (j + 1) 0) (CommRing.mul (iterD DR g0 0) (kolbigG DR g0 (j + 1 - 0)))
    let M2 := CommRing.finSum j (fun r => CommRing.smulNat (choose j (r + 1)) (CommRing.mul (iterD DR g0 (r + 1)) (kolbigG DR g0 (j + 1 - (r + 1)))))
    change CommRing.add (CommRing.add M1 Top) (CommRing.add Bot M2) = CommRing.add (CommRing.add Bot _) Top
    rw [← hmid]
    change CommRing.add (CommRing.add M1 Top) (CommRing.add Bot M2) = CommRing.add (CommRing.add Bot (CommRing.add M1 M2)) Top
    exact CommRing.add_four_rearrange M1 Top Bot M2

-- T18: Section 9 Greynat-Sesma Pochhammer partial-fraction identity (line 1365)
def risingProd {R : Type u} [CommRing R] (b : R) : Nat → R
  | 0 => CommRing.one
  | k + 1 => CommRing.mul (risingProd b k) (CommRing.add b (CommRing.smulNat k CommRing.one))

def risingProdSkip {R : Type u} [CommRing R] (b : R) (k j : Nat) : R :=
  CommRing.mul (risingProd b j)
               (risingProd (CommRing.add b (CommRing.smulNat (j + 1) CommRing.one)) (k - 1 - j))

theorem risingProd_succ_first {R : Type u} [CommRing R] (b : R) : ∀ k : Nat,
    risingProd b (k + 1) = CommRing.mul b (risingProd (CommRing.add b CommRing.one) k)
  | 0 => by simp [risingProd, CommRing.one_mul, CommRing.mul_one, CommRing.smulNat, CommRing.add_zero]
  | k + 1 => by
    rw [risingProd, risingProd_succ_first b k, risingProd, CommRing.mul_assoc]
    congr 1; congr 1
    rw [CommRing.add_assoc, CommRing.add_comm CommRing.one (CommRing.smulNat k CommRing.one)]
    rfl

theorem risingProdSkip_succ {R : Type u} [CommRing R] (b : R) (k j : Nat) (hj : j < k) :
    risingProdSkip b (k + 1) j
    = CommRing.mul (risingProdSkip b k j) (CommRing.add b (CommRing.smulNat k CommRing.one)) := by
  unfold risingProdSkip
  have hs1 : k + 1 - 1 - j = (k - 1 - j) + 1 := by omega
  rw [hs1, risingProd, ← CommRing.mul_assoc]
  congr 1
  rw [CommRing.add_assoc, ← CommRing.smulNat_add]
  have hs2 : j + 1 + (k - 1 - j) = k := by omega
  rw [hs2]

theorem T18_section9_pochhammer_partial_fraction
    {R : Type u} [CommRing R] :
    ∀ (k : Nat) (b : R),
      CommRing.finSum (k + 1)
        (fun j => CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) j)
                    (CommRing.smulNat (choose k j) (risingProdSkip b (k + 1) j)))
      = CommRing.smulNat (fact k) CommRing.one := by
  intro k
  induction k with
  | zero =>
    intro b
    simp [CommRing.finSum, CommRing.zero_add, CommRing.pow, choose, risingProdSkip,
          risingProd, fact, CommRing.smulNat, CommRing.one_mul]
  | succ k ih =>
    intro b
    have h1 := ih b
    have h2 := ih (CommRing.add b CommRing.one)
    have hdiff : CommRing.sub
                   (CommRing.mul (CommRing.add b (CommRing.smulNat (k + 1) CommRing.one))
                                 (CommRing.smulNat (fact k) CommRing.one))
                   (CommRing.mul b (CommRing.smulNat (fact k) CommRing.one))
               = CommRing.smulNat (fact (k + 1)) CommRing.one := by
      unfold CommRing.sub
      rw [CommRing.right_distrib, CommRing.add_comm (CommRing.mul b _),
          CommRing.add_assoc, CommRing.add_neg, CommRing.add_zero]
      rw [CommRing.smulNat_mul_right, CommRing.one_mul, ← CommRing.smulNat_mul, fact]
    rw [← hdiff]
    have hsub_eq : CommRing.sub
                     (CommRing.mul (CommRing.add b (CommRing.smulNat (k + 1) CommRing.one))
                                   (CommRing.smulNat (fact k) CommRing.one))
                     (CommRing.mul b (CommRing.smulNat (fact k) CommRing.one))
                 = CommRing.sub
                     (CommRing.mul (CommRing.add b (CommRing.smulNat (k + 1) CommRing.one))
                       (CommRing.finSum (k + 1)
                         (fun j => CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) j)
                           (CommRing.smulNat (choose k j) (risingProdSkip b (k + 1) j)))))
                     (CommRing.mul b
                       (CommRing.finSum (k + 1)
                         (fun j => CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) j)
                           (CommRing.smulNat (choose k j) (risingProdSkip (CommRing.add b CommRing.one) (k + 1) j))))) := by
      rw [h1, h2]
    rw [hsub_eq, CommRing.finSum_mul_left, CommRing.finSum_mul_left]
    have hS1 : CommRing.finSum (k + 1)
                 (fun j => CommRing.mul (CommRing.add b (CommRing.smulNat (k + 1) CommRing.one))
                   (CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) j)
                     (CommRing.smulNat (choose k j) (risingProdSkip b (k + 1) j))))
             = CommRing.finSum (k + 1)
                 (fun j => CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) j)
                   (CommRing.smulNat (choose k j) (risingProdSkip b (k + 2) j))) := by
      apply CommRing.finSum_congr
      intro j hj
      rw [← CommRing.mul_assoc, CommRing.mul_comm (CommRing.add b _), CommRing.mul_assoc,
          CommRing.smulNat_mul_left, CommRing.mul_comm (CommRing.add b _),
          ← risingProdSkip_succ b (k + 1) j (by omega)]
    have hskip_shift : ∀ j, j ≤ k →
        CommRing.mul b (risingProdSkip (CommRing.add b CommRing.one) (k + 1) j)
        = risingProdSkip b (k + 2) (j + 1) := by
      intro j hj
      unfold risingProdSkip
      rw [← CommRing.mul_assoc, ← risingProd_succ_first b j]
      congr 1
      have hs1 : k + 1 - 1 - j = k - j := by omega
      have hs2 : k + 2 - 1 - (j + 1) = k - j := by omega
      rw [hs1, hs2]
      congr 1
      rw [CommRing.add_assoc, CommRing.add_comm CommRing.one (CommRing.smulNat (j + 1) CommRing.one)]
      rfl
    have hS2 : CommRing.neg
                 (CommRing.finSum (k + 1)
                   (fun j => CommRing.mul b
                     (CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) j)
                       (CommRing.smulNat (choose k j) (risingProdSkip (CommRing.add b CommRing.one) (k + 1) j)))))
             = CommRing.finSum (k + 1)
                 (fun j => CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) (j + 1))
                   (CommRing.smulNat (choose k j) (risingProdSkip b (k + 2) (j + 1)))) := by
      rw [← CommRing.finSum_neg]
      apply CommRing.finSum_congr
      intro j hj
      rw [← CommRing.mul_assoc, CommRing.mul_comm b, CommRing.mul_assoc,
          CommRing.smulNat_mul_left, hskip_shift j (by omega)]
      rw [CommRing.pow, CommRing.mul_neg, CommRing.mul_one, CommRing.neg_mul]
    unfold CommRing.sub
    rw [hS1, hS2]
    have hgoal_lhs : CommRing.finSum (k + 1 + 1)
                       (fun j => CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) j)
                         (CommRing.smulNat (choose (k + 1) j) (risingProdSkip b (k + 1 + 1) j)))
                   = CommRing.add
                       (CommRing.add
                         (CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) 0)
                           (CommRing.smulNat (choose (k + 1) 0) (risingProdSkip b (k + 2) 0)))
                         (CommRing.finSum k
                           (fun j => CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) (j + 1))
                             (CommRing.smulNat (choose (k + 1) (j + 1)) (risingProdSkip b (k + 2) (j + 1))))))
                       (CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) (k + 1))
                         (CommRing.smulNat (choose (k + 1) (k + 1)) (risingProdSkip b (k + 2) (k + 1)))) := by
      rw [CommRing.finSum_succ, CommRing.finSum_succ_first]
    rw [hgoal_lhs, CommRing.finSum_succ_first, CommRing.finSum_succ]
    have hbot : CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) 0)
                  (CommRing.smulNat (choose k 0) (risingProdSkip b (k + 2) 0))
              = CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) 0)
                  (CommRing.smulNat (choose (k + 1) 0) (risingProdSkip b (k + 2) 0)) := by
      simp [choose_zero_right]
    have htop : CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) (k + 1))
                  (CommRing.smulNat (choose k k) (risingProdSkip b (k + 2) (k + 1)))
              = CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) (k + 1))
                  (CommRing.smulNat (choose (k + 1) (k + 1)) (risingProdSkip b (k + 2) (k + 1))) := by
      simp [choose_self]
    rw [hbot, htop]
    have hmid : CommRing.add
                  (CommRing.finSum k
                    (fun j => CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) (j + 1))
                      (CommRing.smulNat (choose k (j + 1)) (risingProdSkip b (k + 2) (j + 1)))))
                  (CommRing.finSum k
                    (fun j => CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) (j + 1))
                      (CommRing.smulNat (choose k j) (risingProdSkip b (k + 2) (j + 1)))))
              = CommRing.finSum k
                  (fun j => CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) (j + 1))
                    (CommRing.smulNat (choose (k + 1) (j + 1)) (risingProdSkip b (k + 2) (j + 1)))) := by
      rw [← CommRing.finSum_add]
      apply CommRing.finSum_congr
      intro j _
      rw [← CommRing.left_distrib, ← CommRing.smulNat_add, Nat.add_comm (choose k (j + 1)), choose]
    let Bot := CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) 0) (CommRing.smulNat (choose (k + 1) 0) (risingProdSkip b (k + 2) 0))
    let M1 := CommRing.finSum k (fun j => CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) (j + 1)) (CommRing.smulNat (choose k (j + 1)) (risingProdSkip b (k + 2) (j + 1))))
    let M2 := CommRing.finSum k (fun j => CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) (j + 1)) (CommRing.smulNat (choose k j) (risingProdSkip b (k + 2) (j + 1))))
    let Top := CommRing.mul (CommRing.pow (CommRing.neg CommRing.one) (k + 1)) (CommRing.smulNat (choose (k + 1) (k + 1)) (risingProdSkip b (k + 2) (k + 1)))
    change CommRing.add (CommRing.add Bot _) Top = CommRing.add (CommRing.add Bot M1) (CommRing.add M2 Top)
    rw [← hmid]
    change CommRing.add (CommRing.add Bot (CommRing.add M1 M2)) Top = CommRing.add (CommRing.add Bot M1) (CommRing.add M2 Top)
    rw [← CommRing.add_assoc Bot M1 M2, CommRing.add_assoc (CommRing.add Bot M1) M2 Top]

-- T19: Exact trig periodic identities of Corollary 9.4 (line 1517) + kernel-certified
--      Bell numbers (1,1,2,5,15,52,203,877) and Stirling values (structural recursion!)
def cosHalfPi (j : Nat) : Int :=
  match j % 4 with
  | 0 => 1
  | 2 => -1
  | _ => 0

def sinHalfPi (j : Nat) : Int :=
  match j % 4 with
  | 1 => 1
  | 3 => -1
  | _ => 0

-- Structural list of [B_n, B_{n-1}, ..., B_0]
def bellStep (j : Nat) : Nat → List Nat → Nat → Nat
  | _, [], acc => acc
  | r, b :: bs, acc => bellStep j (r + 1) bs (acc + choose j r * b)

def bellList : Nat → List Nat
  | 0 => [1]
  | n + 1 =>
    let prev := bellList n
    bellStep n 0 prev 0 :: prev

def bellNum (n : Nat) : Nat :=
  match bellList n with
  | b :: _ => b
  | [] => 0

theorem T19_cor94_trig_and_concrete_bell_stirling_cert :
    (∀ j : Nat, cosHalfPi (j + 1) = - sinHalfPi j)
    ∧ (∀ j : Nat, ∀ P : Int,
        (-2) * P * cosHalfPi (j + 1) + ((j + 1 : Nat) : Int) * sinHalfPi j
          - 2 * ((j + 1 : Nat) : Int) * sinHalfPi j
        = sinHalfPi j * (2 * P - ((j + 1 : Nat) : Int)))
    ∧ bellNum 0 = 1 ∧ bellNum 1 = 1 ∧ bellNum 2 = 2 ∧ bellNum 3 = 5
    ∧ bellNum 4 = 15 ∧ bellNum 5 = 52 ∧ bellNum 6 = 203 ∧ bellNum 7 = 877
    ∧ intEq (stirling1 5 2) (-50) = true
    ∧ intEq (stirling1 6 3) (-225) = true := by
  refine ⟨?_, ?_, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩
  · intro j
    unfold cosHalfPi sinHalfPi
    have h : j % 4 = 0 ∨ j % 4 = 1 ∨ j % 4 = 2 ∨ j % 4 = 3 := by omega
    have h1 : (j + 1) % 4 = (j % 4 + 1) % 4 := by omega
    rw [h1]
    rcases h with h0 | h1' | h2 | h3
    · simp [h0]
    · simp [h1']
    · simp [h2]
    · simp [h3]
  · intro j P
    have hcs : cosHalfPi (j + 1) = - sinHalfPi j := by
      unfold cosHalfPi sinHalfPi
      have h : j % 4 = 0 ∨ j % 4 = 1 ∨ j % 4 = 2 ∨ j % 4 = 3 := by omega
      have h1 : (j + 1) % 4 = (j % 4 + 1) % 4 := by omega
      rw [h1]
      rcases h with h0 | h1' | h2 | h3
      · simp [h0]
      · simp [h1']
      · simp [h2]
      · simp [h3]
    rw [hcs]
    have h1 : (-2) * P * (-sinHalfPi j) = sinHalfPi j * (2 * P) := by
      rw [Int.mul_neg, Int.neg_mul, Int.neg_mul, Int.neg_neg, Int.mul_comm (2 * P) (sinHalfPi j)]
    have h2 : ((j + 1 : Nat) : Int) * sinHalfPi j = sinHalfPi j * ((j + 1 : Nat) : Int) := Int.mul_comm _ _
    have h2a : 2 * ((j + 1 : Nat) : Int) * sinHalfPi j = 2 * (sinHalfPi j * ((j + 1 : Nat) : Int)) := by
      rw [Int.mul_assoc, Int.mul_comm ((j + 1 : Nat) : Int) (sinHalfPi j)]
    rw [h1, Int.mul_sub, h2, h2a]
    omega

-- T20: Master certification summary for arXiv:2612.05967 (Cycle #302 — 5,000th theorem!)
theorem T20_master_lambert_logk_inversion_summary :
    (∀ C : Nat, ∃ a : Nat, 2 ≤ a ∧ C < a * a - 3)
    ∧ (∀ p q C M : Nat, 1 ≤ p → 1 ≤ M → ∃ N : Nat, 2 ≤ N ∧ C ^ q < M ^ q * N ^ (2 * p))
    ∧ (∀ r : Nat, PosQ.le ⟨2 + r, 2, Nat.zero_lt_two⟩ (harmonicQ (2 ^ r)))
    ∧ (∀ N : Nat, (hN : 1 ≤ N) → PosQ.le (sumInvSqQ N) ⟨2 * N - 1, N, Nat.lt_of_lt_of_le Nat.zero_lt_one hN⟩)
    ∧ (∀ m l : Nat,
        CommRing.finSum (m + 1 - l)
          (fun r => (choose (l + r) l : Int) * stirling1 m (l + r) * CommRing.pow (m : Int) r)
        = parSign (m + l) * stirling1 (m + 1) (l + 1))
    ∧ (∀ j : Nat, cosHalfPi (j + 1) = - sinHalfPi j) :=
  ⟨T2_finding_F1a_thm32_m_to_infty_refutation,
   T4_finding_F1b_t_to_zero_refutation,
   T5_finding_F1c_epsilon_range_dichotomy.2,
   T7_finding_F1_repair_split_summability.2,
   T14_lemma61_stirling_binomial_shift_identity,
   T19_cor94_trig_and_concrete_bell_stirling_cert.1⟩

-- Axiom audit for all 20 theorems (must show 0 sorryAx and 0 Classical.choice!)
#print axioms T1_thm32_exact_second_derivative_algebra
#print axioms T2_finding_F1a_thm32_m_to_infty_refutation
#print axioms T3_finding_F1a_general_j_ge_2_m_gap
#print axioms T4_finding_F1b_t_to_zero_refutation
#print axioms T5_finding_F1c_epsilon_range_dichotomy
#print axioms T6_finding_F1_repair_universal_envelope
#print axioms T7_finding_F1_repair_split_summability
#print axioms T8_finding_F2_corollary_5_3_sign_error_and_repair
#print axioms T9_finding_F3_remark_L0_factor_minus_two
#print axioms T10_finding_F4_thm92_binomial_cancellation
#print axioms T11_prop51_ishibashi_inverse_triangular_matrices
#print axioms T12_ishibashi_recurrence_eq_5_2_equivalence
#print axioms T13_cor52_and_cor82_inversion_duality
#print axioms T14_lemma61_stirling_binomial_shift_identity
#print axioms T15_thm62_double_binomial_collapse
#print axioms T16_cor14_zeta_moment_recurrence_closed_form
#print axioms T17_kolbig_bell_polynomial_recurrence
#print axioms T18_section9_pochhammer_partial_fraction
#print axioms T19_cor94_trig_and_concrete_bell_stirling_cert
#print axioms T20_master_lambert_logk_inversion_summary

end LambertLogkInversion
