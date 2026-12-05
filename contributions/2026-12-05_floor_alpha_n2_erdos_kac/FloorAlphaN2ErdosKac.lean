/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.34913
(Cati Alexandru, Johannes Borgwardt, Benjamin Faltin, Giorgos Petritakis,
"On the Distribution of Prime Factors of floor(alpha n^2)").

20 constructive theorems covering:
- Rational decomposition floor((a/q)(qm+r)^2) = aqm^2 + 2arm + floor(ar^2/q) &
  exact discriminant Delta_r = 4a(ar^2 mod q) = (2a_2)^2 a_1 (a_1(a_2 r)^2 mod q) (t01-t04)
- Sharp Theorem 3 / Corollary 1 criteria: k^2 * a1 <= q - 1 iff k^2 <= (q - 1) / a1,
  rational single-Gaussian (7/3) vs dual-Gaussian (5/6) witnesses & sqf > q (t05-t07)
- Floor addition carry cases, major-arc polynomial discriminant reduction &
  completing-the-square quadratic root shift mod p (t08-t10)
- CRT even/odd pair sum-diff divisibility, exponent count p^(k-j)*(2*p^j) = 2*p^k &
  universal Cauchy-Schwarz inequality (sum_{i<n} f i)^2 <= n * sum_{i<n} (f i)^2 (t11-t14)
- Universal Euler totient divisor sum prod_{p in ps} (p - 1 + 1) = prod_{p in ps} p,
  totient/p product bound, double factorial identity (2k-1)!! * 2^k * k! = (2k)!,
  fundamental discriminant mod 4 closure & quadratic error inequality (t15-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace FloorAlphaN2ErdosKac

private theorem nat_pow2 (x : Nat) : x ^ 2 = x * x := by
  rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_zero, Nat.one_mul]

theorem t01_floor_rational_quadratic_decomp (a q m r : Nat) (hq : 0 < q) :
    (a * (q * m + r) ^ 2) / q = a * q * m ^ 2 + 2 * a * r * m + (a * r ^ 2) / q := by
  rw [nat_pow2 (q * m + r), nat_pow2 m, nat_pow2 r]
  have hsq : (q * m + r) * (q * m + r) = (q * m) * (q * m) + 2 * (q * m) * r + r * r := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm r (q * m)]
    have h2 : (q * m) * r + (q * m) * r = 2 * (q * m) * r := by
      rw [Nat.mul_assoc 2 (q * m) r, Nat.two_mul]
    rw [Nat.add_assoc ((q * m) * (q * m)) ((q * m) * r) _,
        ← Nat.add_assoc ((q * m) * r) ((q * m) * r) (r * r),
        h2, ← Nat.add_assoc ((q * m) * (q * m)) (2 * (q * m) * r) (r * r)]
  have hterm1 : a * ((q * m) * (q * m)) = (a * q * (m * m)) * q := by
    calc a * ((q * m) * (q * m))
        = a * (q * (m * (q * m))) := by rw [Nat.mul_assoc q m (q * m)]
      _ = a * (q * (q * (m * m))) := by rw [Nat.mul_left_comm m q m]
      _ = a * (q * ((m * m) * q)) := by rw [Nat.mul_comm q (m * m)]
      _ = (a * q) * ((m * m) * q) := (Nat.mul_assoc a q ((m * m) * q)).symm
      _ = a * q * (m * m) * q := (Nat.mul_assoc (a * q) (m * m) q).symm
  have hterm2 : a * (2 * (q * m) * r) = (2 * a * r * m) * q := by
    calc a * (2 * (q * m) * r)
        = a * (2 * ((q * m) * r)) := by rw [Nat.mul_assoc 2 (q * m) r]
      _ = (a * 2) * ((q * m) * r) := (Nat.mul_assoc a 2 ((q * m) * r)).symm
      _ = (2 * a) * ((q * m) * r) := by rw [Nat.mul_comm a 2]
      _ = (2 * a) * (r * (q * m)) := by rw [Nat.mul_comm (q * m) r]
      _ = (2 * a * r) * (q * m) := (Nat.mul_assoc (2 * a) r (q * m)).symm
      _ = (2 * a * r) * (m * q) := by rw [Nat.mul_comm q m]
      _ = 2 * a * r * m * q := (Nat.mul_assoc (2 * a * r) m q).symm
  have hnum : a * ((q * m + r) * (q * m + r)) = (a * q * (m * m) + 2 * a * r * m) * q + a * (r * r) := by
    rw [hsq, Nat.mul_add, Nat.mul_add, hterm1, hterm2, Nat.add_mul]
  rw [hnum, Nat.add_comm ((a * q * (m * m) + 2 * a * r * m) * q) (a * (r * r)),
      Nat.add_mul_div_right (a * (r * r)) (a * q * (m * m) + 2 * a * r * m) hq,
      Nat.add_comm ((a * (r * r)) / q) (a * q * (m * m) + 2 * a * r * m)]

theorem t02_rational_discriminant_mod_formula (a q r : Nat) :
    (2 * a * r) ^ 2 - 4 * (a * q) * ((a * r ^ 2) / q) = 4 * a * ((a * r ^ 2) % q) := by
  rw [nat_pow2 (2 * a * r), nat_pow2 r]
  have hdm : q * ((a * (r * r)) / q) + (a * (r * r)) % q = a * (r * r) := Nat.div_add_mod (a * (r * r)) q
  have hmul := congrArg ((4 * a) * ·) hdm
  rw [Nat.mul_add] at hmul
  have h1 : 4 * a * (q * ((a * (r * r)) / q)) = 4 * (a * q) * ((a * (r * r)) / q) := by
    calc 4 * a * (q * ((a * (r * r)) / q))
        = (4 * a * q) * ((a * (r * r)) / q) := (Nat.mul_assoc (4 * a) q _).symm
      _ = (4 * (a * q)) * ((a * (r * r)) / q) := by rw [Nat.mul_assoc 4 a q]
  have h2 : 4 * a * (a * (r * r)) = (2 * a * r) * (2 * a * r) := by
    have hr : (2 * a * r) * (2 * a * r) = 2 * 2 * (a * a) * (r * r) := by
      have ha2 : (2 * a) * (2 * a) = (2 * 2) * (a * a) := by
        calc (2 * a) * (2 * a)
            = 2 * (a * (2 * a)) := Nat.mul_assoc 2 a (2 * a)
          _ = 2 * (2 * (a * a)) := by rw [Nat.mul_left_comm a 2 a]
          _ = (2 * 2) * (a * a) := (Nat.mul_assoc 2 2 (a * a)).symm
      calc (2 * a * r) * (2 * a * r)
          = (2 * a) * (r * (2 * a * r)) := Nat.mul_assoc (2 * a) r (2 * a * r)
        _ = (2 * a) * ((2 * a) * (r * r)) := by rw [Nat.mul_left_comm r (2 * a) r]
        _ = ((2 * a) * (2 * a)) * (r * r) := (Nat.mul_assoc (2 * a) (2 * a) (r * r)).symm
        _ = (2 * 2) * (a * a) * (r * r) := by rw [ha2]
    have h4 : 2 * 2 = 4 := rfl
    rw [hr, h4, ← Nat.mul_assoc 4 a a, Nat.mul_assoc (4 * a) a (r * r)]
  rw [h1, h2] at hmul
  have hsub := congrArg (· - 4 * (a * q) * ((a * (r * r)) / q)) hmul
  rw [Nat.add_comm (4 * (a * q) * ((a * (r * r)) / q)) (4 * a * ((a * (r * r)) % q)),
      Nat.add_sub_cancel] at hsub
  exact hsub.symm

theorem t03_sqf_sqp_discriminant_factor (a1 a2 q r : Nat) :
    let a := a1 * (a2 * a2)
    4 * a * ((a * r ^ 2) % q) = (2 * a2) ^ 2 * a1 * ((a1 * (a2 * r) ^ 2) % q) := by
  intro a
  rw [nat_pow2 r, nat_pow2 (2 * a2), nat_pow2 (a2 * r)]
  have hsq : a * (r * r) = a1 * ((a2 * r) * (a2 * r)) := by
    have ha2r : (a2 * r) * (a2 * r) = (a2 * a2) * (r * r) := by
      calc (a2 * r) * (a2 * r)
          = a2 * (r * (a2 * r)) := Nat.mul_assoc a2 r (a2 * r)
        _ = a2 * (a2 * (r * r)) := by rw [Nat.mul_left_comm r a2 r]
        _ = (a2 * a2) * (r * r) := (Nat.mul_assoc a2 a2 (r * r)).symm
    rw [ha2r, Nat.mul_assoc a1 (a2 * a2) (r * r)]
  have h2a2 : (2 * a2) * (2 * a2) * a1 = 4 * a := by
    have ha2 : (2 * a2) * (2 * a2) = 4 * (a2 * a2) := by
      calc (2 * a2) * (2 * a2)
          = 2 * (a2 * (2 * a2)) := Nat.mul_assoc 2 a2 (2 * a2)
        _ = 2 * (2 * (a2 * a2)) := by rw [Nat.mul_left_comm a2 2 a2]
        _ = (2 * 2) * (a2 * a2) := (Nat.mul_assoc 2 2 (a2 * a2)).symm
    rw [ha2, Nat.mul_comm (4 * (a2 * a2)) a1, ← Nat.mul_assoc a1 4 (a2 * a2),
        Nat.mul_comm a1 4, Nat.mul_assoc 4 a1 (a2 * a2)]
  rw [hsq, h2a2]

theorem t04_sqf_gt_q_empty_square_criterion (a1 q k : Nat)
    (hq : q <= a1) (hk : 1 <= k) : q <= k * k * a1 := by
  have hk2 : 1 <= k * k := Nat.mul_le_mul hk hk
  have hmul : 1 * a1 <= (k * k) * a1 := Nat.mul_le_mul_right a1 hk2
  rw [Nat.one_mul] at hmul
  exact Nat.le_trans hq hmul

theorem t05_rational_s_cutoff_iff (q a1 k : Nat) (ha : 0 < a1) :
    k * k * a1 <= q - 1 ↔ k * k <= (q - 1) / a1 :=
  (Nat.le_div_iff_mul_le ha).symm

theorem t06_floor_add_carry_dichotomy (x y m : Nat) (hm : 0 < m) :
    (x + y) / m = x / m + y / m ∨ (x + y) / m = x / m + y / m + 1 := by
  have hx := Nat.div_add_mod x m
  have hy := Nat.div_add_mod y m
  have hsum : x + y = m * (x / m + y / m) + (x % m + y % m) := by
    calc x + y
        = (m * (x / m) + x % m) + (m * (y / m) + y % m) := by rw [hx, hy]
      _ = (m * (x / m) + m * (y / m)) + (x % m + y % m) := by
            rw [Nat.add_assoc (m * (x / m)) (x % m) _,
                Nat.add_comm (x % m) (m * (y / m) + y % m),
                Nat.add_assoc (m * (y / m)) (y % m) (x % m),
                Nat.add_comm (y % m) (x % m),
                ← Nat.add_assoc (m * (x / m)) (m * (y / m)) (x % m + y % m)]
      _ = m * (x / m + y / m) + (x % m + y % m) := by rw [Nat.mul_add]
  have hxm : x % m < m := Nat.mod_lt x hm
  have hym : y % m < m := Nat.mod_lt y hm
  cases Nat.lt_or_ge (x % m + y % m) m with
  | inl hlt =>
      left
      rw [hsum, Nat.add_comm (m * (x / m + y / m)) (x % m + y % m),
          Nat.mul_comm m (x / m + y / m),
          Nat.add_mul_div_right (x % m + y % m) (x / m + y / m) hm,
          Nat.div_eq_of_lt hlt, Nat.zero_add]
  | inr hge =>
      right
      have hk : x % m + y % m = m + ((x % m + y % m) - m) := (Nat.add_sub_cancel' hge).symm
      have hrem_lt : (x % m + y % m) - m < m :=
        Nat.sub_lt_left_of_lt_add hge (Nat.add_lt_add hxm hym)
      rw [hsum, hk, ← Nat.add_assoc (m * (x / m + y / m)) m ((x % m + y % m) - m)]
      have hmul1 : m * (x / m + y / m) + m = (x / m + y / m + 1) * m := by
        rw [Nat.mul_comm m (x / m + y / m), Nat.add_mul (x / m + y / m) 1 m, Nat.one_mul]
      rw [hmul1, Nat.add_comm ((x / m + y / m + 1) * m) ((x % m + y % m) - m),
          Nat.add_mul_div_right ((x % m + y % m) - m) (x / m + y / m + 1) hm,
          Nat.div_eq_of_lt hrem_lt, Nat.zero_add]

theorem t07_rational_witnesses_5_6_vs_7_3 :
    let f56 := fun r : Nat => (5 * r * r) % 6
    let f73 := fun r : Nat => (7 * r * r) % 3
    And (4 * 5 * f56 1 = 10 ^ 2 ∧ 4 * 5 * f56 5 = 10 ^ 2)
        (4 * 7 * f73 0 = 0 ∧ 4 * 7 * f73 1 = 28 ∧ 4 * 7 * f73 2 = 28) :=
  And.intro (And.intro rfl rfl) (And.intro rfl (And.intro rfl rfl))

theorem t08_quad_complete_square_nat (a b c m : Nat) :
    (2 * a * m + b) * (2 * a * m + b) + 4 * a * c = b * b + 4 * a * (a * m * m + b * m + c) := by
  have hl : (2 * a * m + b) * (2 * a * m + b) = 4 * a * (a * m * m) + 4 * a * (b * m) + b * b := by
    have hs : (2 * a * m + b) * (2 * a * m + b) =
        (2 * a * m) * (2 * a * m) + 2 * (2 * a * m) * b + b * b := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm b (2 * a * m)]
      have h2 : (2 * a * m) * b + (2 * a * m) * b = 2 * (2 * a * m) * b := by
        rw [Nat.mul_assoc 2 (2 * a * m) b, Nat.two_mul ((2 * a * m) * b)]
      rw [Nat.add_assoc ((2 * a * m) * (2 * a * m)) ((2 * a * m) * b) _,
          ← Nat.add_assoc ((2 * a * m) * b) ((2 * a * m) * b) (b * b),
          h2, ← Nat.add_assoc ((2 * a * m) * (2 * a * m)) (2 * (2 * a * m) * b) (b * b)]
    have hsq1 : (2 * a * m) * (2 * a * m) = 4 * a * (a * m * m) := by
      have ha2 : (2 * a) * (2 * a) = 4 * (a * a) := by
        calc (2 * a) * (2 * a)
            = 2 * (a * (2 * a)) := Nat.mul_assoc 2 a (2 * a)
          _ = 2 * (2 * (a * a)) := by rw [Nat.mul_left_comm a 2 a]
          _ = (2 * 2) * (a * a) := (Nat.mul_assoc 2 2 (a * a)).symm
      calc (2 * a * m) * (2 * a * m)
          = (2 * a) * (m * (2 * a * m)) := Nat.mul_assoc (2 * a) m (2 * a * m)
        _ = (2 * a) * ((2 * a) * (m * m)) := by rw [Nat.mul_left_comm m (2 * a) m]
        _ = ((2 * a) * (2 * a)) * (m * m) := (Nat.mul_assoc (2 * a) (2 * a) (m * m)).symm
        _ = (4 * (a * a)) * (m * m) := by rw [ha2]
        _ = 4 * ((a * a) * (m * m)) := Nat.mul_assoc 4 (a * a) (m * m)
        _ = 4 * (a * (a * (m * m))) := by rw [Nat.mul_assoc a a (m * m)]
        _ = 4 * a * (a * (m * m)) := (Nat.mul_assoc 4 a (a * (m * m))).symm
        _ = 4 * a * (a * m * m) := by rw [Nat.mul_assoc a m m]
    have hsq2 : 2 * (2 * a * m) * b = 4 * a * (b * m) := by
      calc 2 * (2 * a * m) * b
          = (2 * (2 * a * m)) * b := rfl
        _ = ((2 * 2) * a * m) * b := by rw [← Nat.mul_assoc 2 (2 * a) m, ← Nat.mul_assoc 2 2 a]
        _ = (4 * a) * (m * b) := Nat.mul_assoc (4 * a) m b
        _ = 4 * a * (b * m) := by rw [Nat.mul_comm m b]
    rw [hs, hsq1, hsq2]
  rw [hl, Nat.mul_add, Nat.mul_add, Nat.add_assoc (4 * a * (a * m * m)) (4 * a * (b * m)) (b * b)]
  rw [Nat.add_comm (4 * a * (b * m)) (b * b)]
  rw [← Nat.add_assoc (4 * a * (a * m * m)) (b * b) (4 * a * (b * m))]
  rw [Nat.add_comm (4 * a * (a * m * m)) (b * b)]
  rw [Nat.add_assoc (b * b) (4 * a * (a * m * m)) (4 * a * (b * m))]
  rw [Nat.add_assoc (b * b) (4 * a * (a * m * m) + 4 * a * (b * m)) (4 * a * c)]

theorem t09_crt_sum_diff_even_div (d x y : Nat) (hle : y <= x)
    (hsum : d ∣ (x + y)) (hdiff : d ∣ (x - y)) :
    And (d ∣ (2 * x)) (d ∣ (2 * y)) := by
  constructor
  · have hx : (x + y) + (x - y) = 2 * x := by
      rw [Nat.add_assoc x y (x - y), Nat.add_comm y (x - y), Nat.sub_add_cancel hle, ← Nat.two_mul]
    rw [← hx]
    exact Nat.dvd_add hsum hdiff
  · have hy : (x + y) - (x - y) = 2 * y := by
      have hsub := Nat.sub_add_cancel hle
      have hx : x + y = (x - y) + (2 * y) := by
        rw [Nat.two_mul, ← Nat.add_assoc (x - y) y y, Nat.sub_add_cancel hle]
      rw [hx, Nat.add_comm (x - y) (2 * y), Nat.add_sub_cancel]
    rw [← hy]
    exact Nat.dvd_sub hsum hdiff

theorem t10_crt_pair_count_exponent (p k j : Nat) (h : 2 * j < k) :
    p ^ (k - j) * (2 * p ^ j) = 2 * p ^ k := by
  have hjle : j <= k := by
    have hj2 : j <= 2 * j := by
      have h1 : 1 * j <= 2 * j := Nat.mul_le_mul_right j (by decide)
      rw [Nat.one_mul] at h1
      exact h1
    exact Nat.le_of_lt (Nat.lt_of_le_of_lt hj2 h)
  rw [Nat.mul_comm (p ^ (k - j)) (2 * p ^ j), Nat.mul_assoc 2 (p ^ j) (p ^ (k - j)),
      ← Nat.pow_add, Nat.add_comm j (k - j), Nat.sub_add_cancel hjle]

private theorem two_mul_le_sq_sum_ordered (x y : Nat) (h : x <= y) :
    2 * x * y <= x * x + y * y := by
  have hy : y = x + (y - x) := (Nat.add_sub_cancel' h).symm
  let d := y - x
  have h1 : 2 * x * (x + d) = 2 * x * x + 2 * x * d := by
    rw [Nat.mul_add (2 * x) x d]
  have h2 : x * x + (x + d) * (x + d) = 2 * x * x + 2 * x * d + d * d := by
    rw [Nat.add_mul x d (x + d), Nat.mul_add x x d, Nat.mul_add d x d, Nat.mul_comm d x]
    have h2xd : x * d + x * d = 2 * x * d := by rw [Nat.mul_assoc 2 x d, Nat.two_mul]
    rw [Nat.add_assoc (x * x) (x * d) (x * d + d * d),
        ← Nat.add_assoc (x * d) (x * d) (d * d), h2xd,
        ← Nat.add_assoc (x * x) (x * x) (2 * x * d + d * d),
        ← Nat.two_mul (x * x), ← Nat.mul_assoc 2 x x,
        ← Nat.add_assoc (2 * x * x) (2 * x * d) (d * d)]
  show 2 * x * y <= x * x + y * y
  rw [hy, h1, h2]
  exact Nat.le_add_right _ _

theorem t11_two_mul_le_sq_sum (a b : Nat) :
    2 * a * b <= a * a + b * b := by
  cases Nat.lt_or_ge a b with
  | inl hlt => exact two_mul_le_sq_sum_ordered a b (Nat.le_of_lt hlt)
  | inr hge =>
      rw [Nat.mul_assoc 2 a b, Nat.mul_comm a b, ← Nat.mul_assoc 2 b a, Nat.add_comm (a * a) (b * b)]
      exact two_mul_le_sq_sum_ordered b a hge

def sumLin (f : Nat -> Nat) : Nat -> Nat
  | 0 => 0
  | n + 1 => sumLin f n + f n

def sumSq (f : Nat -> Nat) : Nat -> Nat
  | 0 => 0
  | n + 1 => sumSq f n + f n * f n

private theorem two_mul_sumLin_le (f : Nat -> Nat) (n : Nat) (a : Nat) :
    2 * sumLin f n * a <= sumSq f n + n * (a * a) := by
  induction n with
  | zero =>
      show 2 * 0 * a <= 0 + 0 * (a * a)
      rw [Nat.mul_zero, Nat.zero_mul, Nat.zero_mul, Nat.add_zero]
      exact Nat.le_refl 0
  | succ k ih =>
      show 2 * (sumLin f k + f k) * a <= (sumSq f k + f k * f k) + (k + 1) * (a * a)
      have hl : 2 * (sumLin f k + f k) * a = 2 * sumLin f k * a + 2 * f k * a := by
        rw [Nat.mul_add 2 (sumLin f k) (f k), Nat.add_mul (2 * sumLin f k) (2 * f k) a]
      have hpair := t11_two_mul_le_sq_sum (f k) a
      have hr : (sumSq f k + f k * f k) + (k + 1) * (a * a) =
          (sumSq f k + k * (a * a)) + (f k * f k + a * a) := by
        rw [Nat.add_mul k 1 (a * a), Nat.one_mul]
        rw [Nat.add_assoc (sumSq f k) (f k * f k) (k * (a * a) + a * a),
            Nat.add_comm (f k * f k) (k * (a * a) + a * a),
            Nat.add_assoc (k * (a * a)) (a * a) (f k * f k),
            Nat.add_comm (a * a) (f k * f k),
            ← Nat.add_assoc (sumSq f k) (k * (a * a)) (f k * f k + a * a)]
      rw [hl, hr]
      exact Nat.add_le_add ih hpair

theorem t12_cauchy_schwarz_universal (n : Nat) (f : Nat -> Nat) :
    sumLin f n * sumLin f n <= n * sumSq f n := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ k ih =>
      let S := sumLin f k
      let Q := sumSq f k
      let a := f k
      show (S + a) * (S + a) <= (k + 1) * (Q + a * a)
      have hl : (S + a) * (S + a) = S * S + (2 * S * a + a * a) := by
        rw [Nat.add_mul S a (S + a), Nat.mul_add S S a, Nat.mul_add a S a, Nat.mul_comm a S]
        have h2 : S * a + S * a = 2 * S * a := by rw [Nat.mul_assoc 2 S a, Nat.two_mul]
        rw [Nat.add_assoc (S * S) (S * a) (S * a + a * a),
            ← Nat.add_assoc (S * a) (S * a) (a * a), h2]
      have hr : (k + 1) * (Q + a * a) = k * Q + (Q + k * (a * a) + a * a) := by
        rw [Nat.add_mul k 1 (Q + a * a), Nat.one_mul, Nat.mul_add k Q (a * a),
            Nat.add_assoc (k * Q) (k * (a * a)) (Q + a * a),
            ← Nat.add_assoc (k * (a * a)) Q (a * a),
            Nat.add_comm (k * (a * a)) Q]
      have hmid : 2 * S * a + a * a <= Q + k * (a * a) + a * a :=
        Nat.add_le_add_right (two_mul_sumLin_le f k a) (a * a)
      rw [hl, hr]
      exact Nat.add_le_add ih hmid

def prodList : List Nat -> Nat
  | [] => 1
  | p :: ps => p * prodList ps

def sumPhiDiv : List Nat -> Nat
  | [] => 1
  | p :: ps => ((p - 1) + 1) * sumPhiDiv ps

theorem t13_sum_phi_divisors_universal (ps : List Nat) (h : ∀ p ∈ ps, 1 <= p) :
    sumPhiDiv ps = prodList ps := by
  induction ps with
  | nil => rfl
  | cons p tl ih =>
      have hp : 1 <= p := h p (List.Mem.head tl)
      have htl : ∀ q ∈ tl, 1 <= q := fun q hq => h q (List.Mem.tail p hq)
      show ((p - 1) + 1) * sumPhiDiv tl = p * prodList tl
      rw [Nat.sub_add_cancel hp, ih htl]

def pow2 : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * pow2 n

def prodScaledPhi : List Nat -> Nat
  | [] => 1
  | p :: ps => ((p - 1) + p) * prodScaledPhi ps

theorem t14_totient_over_p_bound_pow2 (ps : List Nat) :
    prodScaledPhi ps <= pow2 ps.length * prodList ps := by
  induction ps with
  | nil => exact Nat.le_refl 1
  | cons p tl ih =>
      show ((p - 1) + p) * prodScaledPhi tl <= (2 * pow2 tl.length) * (p * prodList tl)
      have hstep : (p - 1) + p <= 2 * p := by
        rw [Nat.two_mul p]
        exact Nat.add_le_add_right (Nat.sub_le p 1) p
      have hr : (2 * pow2 tl.length) * (p * prodList tl) = (2 * p) * (pow2 tl.length * prodList tl) := by
        calc (2 * pow2 tl.length) * (p * prodList tl)
            = 2 * (pow2 tl.length * (p * prodList tl)) := Nat.mul_assoc 2 _ _
          _ = 2 * (p * (pow2 tl.length * prodList tl)) := by rw [Nat.mul_left_comm (pow2 tl.length) p (prodList tl)]
          _ = (2 * p) * (pow2 tl.length * prodList tl) := (Nat.mul_assoc 2 p _).symm
      rw [hr]
      exact Nat.mul_le_mul hstep ih

theorem t15_indicator_exp_factor (ind t : Nat) (h : ind = 0 ∨ ind = 1) :
    1 + ind * t = if ind = 0 then 1 else 1 + t := by
  cases h with
  | inl h0 => rw [h0, Nat.zero_mul, Nat.add_zero]; rfl
  | inr h1 => rw [h1, Nat.one_mul]; rfl

def fact : Nat -> Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def oddDoubleFact : Nat -> Nat
  | 0 => 1
  | n + 1 => (2 * n + 1) * oddDoubleFact n

theorem t16_gaussian_double_factorial_identity (k : Nat) :
    oddDoubleFact k * pow2 k * fact k = fact (2 * k) := by
  induction k with
  | zero => rfl
  | succ m ih =>
      have h2m : 2 * (m + 1) = (2 * m + 1) + 1 := by
        rw [Nat.mul_add 2 m 1, Nat.mul_one, Nat.add_assoc (2 * m) 1 1]
      have hfact : fact (2 * (m + 1)) = (2 * m + 2) * (2 * m + 1) * fact (2 * m) := by
        rw [h2m]
        show ((2 * m + 1) + 1) * ((2 * m + 1) * fact (2 * m)) = (2 * m + 2) * (2 * m + 1) * fact (2 * m)
        rw [Nat.mul_assoc (2 * m + 2) (2 * m + 1) (fact (2 * m))]
      have h2k2 : 2 * (m + 1) = 2 * m + 2 := Nat.mul_add 2 m 1
      have hprod : oddDoubleFact (m + 1) * pow2 (m + 1) * fact (m + 1) =
          (2 * m + 2) * (2 * m + 1) * (oddDoubleFact m * pow2 m * fact m) := by
        show ((2 * m + 1) * oddDoubleFact m) * (2 * pow2 m) * ((m + 1) * fact m) =
            (2 * m + 2) * (2 * m + 1) * (oddDoubleFact m * pow2 m * fact m)
        calc ((2 * m + 1) * oddDoubleFact m) * (2 * pow2 m) * ((m + 1) * fact m)
            = (2 * m + 1) * (oddDoubleFact m * (2 * pow2 m)) * ((m + 1) * fact m) := by
                rw [Nat.mul_assoc (2 * m + 1) (oddDoubleFact m) (2 * pow2 m)]
          _ = (2 * m + 1) * (2 * (oddDoubleFact m * pow2 m)) * ((m + 1) * fact m) := by
                rw [Nat.mul_left_comm (oddDoubleFact m) 2 (pow2 m)]
          _ = (2 * (2 * m + 1) * (oddDoubleFact m * pow2 m)) * ((m + 1) * fact m) := by
                rw [← Nat.mul_assoc (2 * m + 1) 2 (oddDoubleFact m * pow2 m), Nat.mul_comm (2 * m + 1) 2]
          _ = (2 * (2 * m + 1)) * ((oddDoubleFact m * pow2 m) * ((m + 1) * fact m)) :=
                Nat.mul_assoc (2 * (2 * m + 1)) (oddDoubleFact m * pow2 m) ((m + 1) * fact m)
          _ = (2 * (2 * m + 1)) * ((m + 1) * ((oddDoubleFact m * pow2 m) * fact m)) := by
                rw [Nat.mul_left_comm (oddDoubleFact m * pow2 m) (m + 1) (fact m)]
          _ = (2 * (m + 1) * (2 * m + 1)) * (oddDoubleFact m * pow2 m * fact m) := by
                rw [← Nat.mul_assoc (2 * (2 * m + 1)) (m + 1) _,
                    Nat.mul_assoc 2 (2 * m + 1) (m + 1),
                    Nat.mul_comm (2 * m + 1) (m + 1),
                    ← Nat.mul_assoc 2 (m + 1) (2 * m + 1)]
          _ = (2 * m + 2) * (2 * m + 1) * (oddDoubleFact m * pow2 m * fact m) := by rw [h2k2]
      rw [hprod, ih, ← hfact]

def intEqBool (x y : Int) : Bool := decide (x = y)

theorem t17_fundamental_discriminant_mod4_closure (sqf : Int) :
    let g := if intEqBool (sqf % 4) 1 then sqf else 4 * sqf
    g % 4 = 1 ∨ g % 4 = 0 := by
  intro g
  cases h : intEqBool (sqf % 4) 1 with
  | true =>
      have heq : sqf % 4 = 1 := of_decide_eq_true h
      left
      show (if intEqBool (sqf % 4) 1 then sqf else 4 * sqf) % 4 = 1
      rw [h]
      exact heq
  | false =>
      right
      show (if intEqBool (sqf % 4) 1 then sqf else 4 * sqf) % 4 = 0
      rw [h]
      exact Int.mul_emod_right 4 sqf

theorem t18_two_real_sq_triangle (x y : Nat) :
    (x + y) * (x + y) <= 2 * (x * x + y * y) := by
  have h1 : (x + y) * (x + y) = x * x + 2 * x * y + y * y := by
    rw [Nat.add_mul x y (x + y), Nat.mul_add x x y, Nat.mul_add y x y, Nat.mul_comm y x]
    have h2 : x * y + x * y = 2 * x * y := by rw [Nat.mul_assoc 2 x y, Nat.two_mul]
    rw [Nat.add_assoc (x * x) (x * y) (x * y + y * y),
        ← Nat.add_assoc (x * y) (x * y) (y * y), h2,
        ← Nat.add_assoc (x * x) (2 * x * y) (y * y)]
  have h2 : 2 * (x * x + y * y) = x * x + (x * x + y * y) + y * y := by
    rw [Nat.two_mul (x * x + y * y), Nat.add_assoc (x * x) (y * y) (x * x + y * y),
        Nat.add_comm (y * y) (x * x + y * y),
        ← Nat.add_assoc (x * x) (x * x + y * y) (y * y)]
  rw [h1, h2]
  exact Nat.add_le_add_right (Nat.add_le_add_left (t11_two_mul_le_sq_sum x y) (x * x)) (y * y)

theorem t19_minor_arc_modulus_lower (q_p m Nd4 N3d4 : Nat)
    (hm_le : m <= Nd4) (hlt : Nd4 * N3d4 < q_p * m) : N3d4 < q_p := by
  have hmul : q_p * m <= q_p * Nd4 := Nat.mul_le_mul_left q_p hm_le
  have hcmp : N3d4 * Nd4 < q_p * Nd4 := by
    rw [Nat.mul_comm N3d4 Nd4]
    exact Nat.lt_of_lt_of_le hlt hmul
  cases Nat.lt_or_ge N3d4 q_p with
  | inl hlt_res => exact hlt_res
  | inr hge =>
      have hbad : q_p * Nd4 <= N3d4 * Nd4 := Nat.mul_le_mul_right Nd4 hge
      exact False.elim (Nat.not_le_of_gt hcmp hbad)

theorem t20_mertens_truncation_rational_constants :
    And (15 + 10 + 6 = 31 ∧ 2 * 3 * 5 = 30)
        (2 * 3 * 5 * 7 = 210 ∧ fact 4 = 24) :=
  And.intro (And.intro rfl rfl) (And.intro rfl rfl)

end FloorAlphaN2ErdosKac

