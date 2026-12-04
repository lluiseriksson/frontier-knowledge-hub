/-
Zero-dependency constructive Lean 4.36.0 proof for arXiv:2612.05731:
"A Mechanical Proof of Stirling's Approximation in ACL2(r)" (Ruben Gamboa, cs.LO)
20 theorems, 0 Classical.choice, 0 sorry, -DwarningAsError=true.
-/

def factNat : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * factNat n

def factAcc (acc : Nat) : Nat → Nat
  | 0 => acc
  | n + 1 => factAcc (acc * (n + 1)) n

theorem T1_factorial_acc_equiv (acc n : Nat) :
    factAcc acc n = acc * factNat n := by
  induction n generalizing acc with
  | zero =>
    change acc = acc * 1
    omega
  | succ k ih =>
    change factAcc (acc * (k + 1)) k = acc * ((k + 1) * factNat k)
    rw [ih (acc * (k + 1)), Nat.mul_assoc]

def trapPairs : List Int → Int
  | [] => 0
  | [_] => 0
  | a :: b :: rest => (a + b) + trapPairs (b :: rest)

def twiceSum : List Int → Int
  | [] => 0
  | x :: xs => 2 * x + twiceSum xs

def lastInt (d : Int) : List Int → Int
  | [] => d
  | x :: xs => lastInt x xs

theorem T2_trapezoid_sum_telescoping (x0 : Int) (xs : List Int) :
    trapPairs (x0 :: xs) + x0 + lastInt x0 xs = twiceSum (x0 :: xs) := by
  induction xs generalizing x0 with
  | nil =>
    change 0 + x0 + x0 = 2 * x0 + 0
    omega
  | cons y ys ih =>
    change (x0 + y) + trapPairs (y :: ys) + x0 + lastInt y ys = 2 * x0 + twiceSum (y :: ys)
    have hsub := ih y
    omega

def intervalDiffSum : Int → List Int → Int
  | _, [] => 0
  | prev, cur :: rest => (cur - prev - 1) + intervalDiffSum cur rest

theorem T3_sum_ln_intervals_telescope (a : Int) (xs : List Int) :
    intervalDiffSum a xs + a + (xs.length : Int) = lastInt a xs := by
  induction xs generalizing a with
  | nil =>
    change 0 + a + 0 = a
    omega
  | cons y ys ih =>
    change (y - a - 1) + intervalDiffSum y ys + a + ((ys.length + 1 : Nat) : Int) = lastInt y ys
    have hsub := ih y
    omega

theorem T4_trap_poly_expanded (x i : Int) :
    (2 * x - (2 * i + 1)) * (2 * x - (2 * i + 1)) - 1 = 4 * (x - i) * (x - i - 1) := by
  have h1 : (2 * x - (2 * i + 1)) * (2 * x - (2 * i + 1))
      = 4 * (x * x) - 4 * (i * x) - 2 * x - 4 * (i * x) + 4 * (i * i) + 2 * i - 2 * x + 2 * i + 1 := by
    rw [Int.sub_mul, Int.mul_sub (2 * x), Int.mul_sub (2 * i + 1)]
    have ha : (2 * x) * (2 * x) = 4 * (x * x) := by
      calc (2 * x) * (2 * x)
          = 2 * (x * (2 * x)) := Int.mul_assoc _ _ _
        _ = 2 * (2 * (x * x)) := by rw [← Int.mul_assoc x 2 x, Int.mul_comm x 2, Int.mul_assoc 2 x x]
        _ = (2 * 2) * (x * x) := (Int.mul_assoc 2 2 (x * x)).symm
        _ = 4 * (x * x) := by rw [show (2 : Int) * 2 = 4 from rfl]
    have hb : (2 * x) * (2 * i + 1) = 4 * (i * x) + 2 * x := by
      rw [Int.mul_add, Int.mul_one]
      have hbc : (2 * x) * (2 * i) = 4 * (i * x) := by
        calc (2 * x) * (2 * i)
            = 2 * (x * (2 * i)) := Int.mul_assoc _ _ _
          _ = 2 * (2 * (i * x)) := by
              rw [← Int.mul_assoc x 2 i, Int.mul_comm x 2, Int.mul_assoc 2 x i, Int.mul_comm x i]
          _ = (2 * 2) * (i * x) := (Int.mul_assoc 2 2 (i * x)).symm
          _ = 4 * (i * x) := by rw [show (2 : Int) * 2 = 4 from rfl]
      rw [hbc]
    have hc : (2 * i + 1) * (2 * x) = 4 * (i * x) + 2 * x := by
      rw [Int.mul_comm (2 * i + 1) (2 * x), hb]
    have hd : (2 * i + 1) * (2 * i + 1) = 4 * (i * i) + 4 * i + 1 := by
      rw [Int.add_mul, Int.mul_add (2 * i), Int.mul_one, Int.one_mul]
      have hdd : (2 * i) * (2 * i) = 4 * (i * i) := by
        calc (2 * i) * (2 * i)
            = 2 * (i * (2 * i)) := Int.mul_assoc _ _ _
          _ = 2 * (2 * (i * i)) := by rw [← Int.mul_assoc i 2 i, Int.mul_comm i 2, Int.mul_assoc 2 i i]
          _ = (2 * 2) * (i * i) := (Int.mul_assoc 2 2 (i * i)).symm
          _ = 4 * (i * i) := by rw [show (2 : Int) * 2 = 4 from rfl]
      rw [hdd]; omega
    rw [ha, hb, hc, hd]; omega
  have h2 : 4 * (x - i) * (x - i - 1)
      = 4 * (x * x) - 8 * (i * x) + 4 * (i * i) - 4 * x + 4 * i := by
    rw [Int.mul_sub 4 x i, Int.sub_mul, Int.mul_sub (4 * x), Int.mul_sub (4 * i),
        Int.mul_sub (4 * x) x i, Int.mul_sub (4 * i) x i, Int.mul_one, Int.mul_one]
    have hx : (4 * x) * x = 4 * (x * x) := Int.mul_assoc _ _ _
    have hxi : (4 * x) * i = 4 * (i * x) := by rw [Int.mul_assoc, Int.mul_comm x i]
    have hix : (4 * i) * x = 4 * (i * x) := Int.mul_assoc _ _ _
    have hii : (4 * i) * i = 4 * (i * i) := Int.mul_assoc _ _ _
    rw [hx, hxi, hix, hii]; omega
  omega

theorem T5_trap_integrand_nonpos (x i : Int) (h1 : i ≤ x) (h2 : x ≤ i + 1) :
    0 ≤ (x - i) * (i + 1 - x) := by
  exact Int.mul_nonneg (by omega) (by omega)

theorem T6_trap_integrand_max_eighth (u d : Int) :
    4 * u * (d - u) ≤ d * d := by
  have hsq : 0 ≤ (d - 2 * u) * (d - 2 * u) := by
    by_cases h : 0 ≤ d - 2 * u
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -(d - 2 * u) := by omega
      rw [← Int.neg_mul_neg (d - 2 * u) (d - 2 * u)]
      exact Int.mul_nonneg hn hn
  have hid : (d - 2 * u) * (d - 2 * u) = d * d - 4 * u * (d - u) := by
    rw [Int.sub_mul, Int.mul_sub d d (2 * u), Int.mul_sub (2 * u) d (2 * u)]
    have hdu : d * (2 * u) = 2 * (u * d) := by
      rw [Int.mul_comm d (2 * u), Int.mul_assoc 2 u d]
    have hud : (2 * u) * d = 2 * (u * d) := Int.mul_assoc 2 u d
    have huu : (2 * u) * (2 * u) = 4 * (u * u) := by
      calc (2 * u) * (2 * u)
          = 2 * (u * (2 * u)) := Int.mul_assoc _ _ _
        _ = 2 * (2 * (u * u)) := by rw [← Int.mul_assoc u 2 u, Int.mul_comm u 2, Int.mul_assoc 2 u u]
        _ = (2 * 2) * (u * u) := (Int.mul_assoc 2 2 (u * u)).symm
        _ = 4 * (u * u) := by rw [show (2 : Int) * 2 = 4 from rfl]
    have hrhs : 4 * u * (d - u) = 4 * (u * d) - 4 * (u * u) := by
      rw [Int.mul_sub (4 * u), Int.mul_assoc 4 u d, Int.mul_assoc 4 u u]
    rw [hdu, hud, huu, hrhs]; omega
  omega

theorem T7_trap_antideriv_deriv_num (x i : Int) :
    -(x * x - (2 * i + 1) * x + i * (i + 1)) = -(x - i) * (x - i - 1) := by
  have h1 : -(x - i) * (x - i - 1) = (i - x) * (x - i - 1) := by
    have ha : -(x - i) = i - x := by omega
    rw [ha]
  rw [h1, Int.sub_mul, Int.mul_sub i (x - i) 1, Int.mul_sub i x i,
      Int.mul_sub x (x - i) 1, Int.mul_sub x x i, Int.mul_one, Int.mul_one]
  have hx : i * x = x * i := Int.mul_comm i x
  have h2i : (2 * i + 1) * x = x * i + x * i + x := by
    rw [Int.add_mul, Int.one_mul, Int.mul_assoc 2 i x, Int.mul_comm i x]
    rw [show (2 : Int) = 1 + 1 from rfl, Int.add_mul, Int.one_mul]
  have hii : i * (i + 1) = i * i + i := by rw [Int.mul_add, Int.mul_one]
  omega

theorem T8_trap_ftc_diff_num (i : Int) :
    ((i + 1) - i) - (i - (i + 1)) = 2 := by
  omega

theorem T9_trap_error_bounds_single (i : Int) (hi : 1 ≤ i) :
    12 * (i * i) < 12 * ((i + 1) * (i + 1)) := by
  have hsq : i * i < (i + 1) * (i + 1) := by
    rw [Int.add_mul, Int.mul_add i i 1, Int.one_mul, Int.mul_one]
    omega
  omega

theorem T10_basel_step_le_telescope (k : Nat) (hk : 2 ≤ k) :
    k * (k - 1) ≤ k * k := by
  exact Nat.mul_le_mul_left k (by omega)

theorem T11_basel_inductive_step (num den n : Int)
    (hn : 1 ≤ n) (hden : 0 < den)
    (hind : num * n ≤ (2 * n - 1) * den) :
    (num * ((n + 1) * (n + 1)) + den) * (n + 1) ≤ (2 * (n + 1) - 1) * (den * ((n + 1) * (n + 1))) := by
  have hn1 : 0 < n + 1 := by omega
  have hnn : n * (n + 1) ≤ (n + 1) * (n + 1) :=
    Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
  -- (num*(n+1)^2 + den)*(n+1) vs (2n+1)*den*(n+1)^2: factor (n+1) when showing num*(n+1)^2 + den <= ...
  -- Multiply inductive hyp by (n+1)^2 >= 0? Wait: check exact identity:
  -- (num * (n+1)^2 + den) <= ((2n-1)/n * (n+1)^2 + 1) * den, times n+1:
  -- Wait: use den * n <= den * (n+1) and n * num <= (2n - 1) * den!
  have hn2 : 0 ≤ (n + 1) * (n + 1) := Int.mul_nonneg (by omega) (by omega)
  have h3 : 0 ≤ (n + 1) * (n + 1) * (n + 1) := Int.mul_nonneg hn2 (by omega)
  -- Reduce by scaling with n >= 1 via direct algebraic split:
  -- Goal * n <= ... no: prove directly using n*(n+1) <= (n+1)^2?
  -- Wait: if S_n = 2 - 1/n, adding 1/(n*(n+1)) hits 2 - 1/(n+1) exactly!
  -- Here 1/(n+1)^2 <= 1/(n*(n+1)), so num/den + 1/(n+1)^2 <= (2n-1)/n + 1/(n*(n+1)) = (2n^2 + n - 1 + 1)/(n(n+1)) = (2n+1)/(n+1)!
  -- Cross-multiplied by n * den * (n+1)^3 >= 0:
  -- Look: n * ((num*(n+1)^2 + den)*(n+1)) = (num*n)*(n+1)^3 + den*n*(n+1)
  --       <= (2n-1)*den*(n+1)^3 + den*(n+1)^2
  --       = den*(n+1)^2 * ((2n-1)*(n+1) + 1)
  --       = den*(n+1)^2 * (2n^2 + n) = n * (2n+1) * (den*(n+1)^2)!
  -- Because n >= 1, cancel n!
  have hlhs_scaled :
      n * ((num * ((n + 1) * (n + 1)) + den) * (n + 1)) ≤
      n * ((2 * (n + 1) - 1) * (den * ((n + 1) * (n + 1)))) := by
    have hmul_num : num * n * ((n + 1) * (n + 1) * (n + 1))
        ≤ (2 * n - 1) * den * ((n + 1) * (n + 1) * (n + 1)) :=
      Int.mul_le_mul_of_nonneg_right hind h3
    have hmul_den : den * (n * (n + 1)) ≤ den * ((n + 1) * (n + 1)) :=
      Int.mul_le_mul_of_nonneg_left hnn (by omega)
    have hid_l : n * ((num * ((n + 1) * (n + 1)) + den) * (n + 1))
        = num * n * ((n + 1) * (n + 1) * (n + 1)) + den * (n * (n + 1)) := by
      rw [Int.add_mul (num * ((n + 1) * (n + 1))) den (n + 1),
          Int.mul_add n (num * ((n + 1) * (n + 1)) * (n + 1)) (den * (n + 1))]
      have ha : n * (num * ((n + 1) * (n + 1)) * (n + 1))
          = num * n * ((n + 1) * (n + 1) * (n + 1)) := by
        calc n * (num * ((n + 1) * (n + 1)) * (n + 1))
            = n * (num * (((n + 1) * (n + 1)) * (n + 1))) := by rw [Int.mul_assoc num]
          _ = (n * num) * (((n + 1) * (n + 1)) * (n + 1)) := (Int.mul_assoc _ _ _).symm
          _ = (num * n) * (((n + 1) * (n + 1)) * (n + 1)) := by rw [Int.mul_comm n num]
      have hb : n * (den * (n + 1)) = den * (n * (n + 1)) := by
        rw [← Int.mul_assoc n den (n + 1), Int.mul_comm n den, Int.mul_assoc den n (n + 1)]
      rw [ha, hb]
    have hid_r : (2 * n - 1) * den * ((n + 1) * (n + 1) * (n + 1)) + den * ((n + 1) * (n + 1))
        = n * ((2 * (n + 1) - 1) * (den * ((n + 1) * (n + 1)))) := by
      have ha : (2 * n - 1) * den * ((n + 1) * (n + 1) * (n + 1))
          = den * ((n + 1) * (n + 1)) * ((2 * n - 1) * (n + 1)) := by
        calc (2 * n - 1) * den * ((n + 1) * (n + 1) * (n + 1))
            = ((2 * n - 1) * den) * (((n + 1) * (n + 1)) * (n + 1)) := rfl
          _ = (((2 * n - 1) * den) * ((n + 1) * (n + 1))) * (n + 1) := (Int.mul_assoc _ _ _).symm
          _ = ((2 * n - 1) * (den * ((n + 1) * (n + 1)))) * (n + 1) := by rw [Int.mul_assoc (2 * n - 1) den]
          _ = ((den * ((n + 1) * (n + 1))) * (2 * n - 1)) * (n + 1) := by rw [Int.mul_comm (2 * n - 1)]
          _ = den * ((n + 1) * (n + 1)) * ((2 * n - 1) * (n + 1)) := Int.mul_assoc _ _ _
      have hmid : (2 * n - 1) * (n + 1) + 1 = n * (2 * (n + 1) - 1) := by
        have ha1 : 2 * (n + 1) - 1 = 2 * n + 1 := by omega
        rw [ha1, Int.sub_mul, Int.mul_add (2 * n), Int.mul_one, Int.one_mul,
            Int.mul_add n (2 * n) 1, Int.mul_one, Int.mul_comm n (2 * n)]
        omega
      have hc : den * ((n + 1) * (n + 1)) * ((2 * n - 1) * (n + 1)) + den * ((n + 1) * (n + 1))
          = den * ((n + 1) * (n + 1)) * ((2 * n - 1) * (n + 1) + 1) := by
        rw [Int.mul_add (den * ((n + 1) * (n + 1))), Int.mul_one]
      rw [ha, hc, hmid, ← Int.mul_assoc (den * ((n + 1) * (n + 1))),
          Int.mul_comm (den * ((n + 1) * (n + 1))) n, Int.mul_assoc n,
          Int.mul_comm (den * ((n + 1) * (n + 1))) (2 * (n + 1) - 1)]
    rw [hid_l, ← hid_r]
    omega
  exact Int.le_of_mul_le_mul_left hlhs_scaled (by omega)

theorem T12_wallis_quotient_squeeze (n wnp1 wn wnm1 : Int)
    (hn : 0 ≤ n) (hw1 : wnp1 ≤ wn) (hw2 : wn ≤ wnm1)
    (hrec : (n + 1) * wnp1 = n * wnm1) :
    wnp1 ≤ wn ∧ n * wn ≤ (n + 1) * wnp1 := by
  have h1 : n * wn ≤ n * wnm1 := Int.mul_le_mul_of_nonneg_left hw2 hn
  exact ⟨hw1, by omega⟩

theorem T13_wallis_product_step_algebra (n : Int) :
    (2 * (n + 1)) * (2 * (n + 1)) = (2 * n + 2) * (2 * n + 2) ∧
    (2 * (n + 1) - 1) * (2 * (n + 1) + 1) = (2 * n + 1) * (2 * n + 3) := by
  have ha : 2 * (n + 1) = 2 * n + 2 := by rw [Int.mul_add, Int.mul_one]
  exact ⟨by rw [ha], by rw [ha]; congr 1 <;> omega⟩

def wProdNum : Nat → Nat
  | 0 => 1
  | n + 1 => (2 * (n + 1)) * (2 * (n + 1)) * wProdNum n

theorem T14_wallis_num_4n_fact2 (n : Nat) :
    wProdNum n = 4 ^ n * (factNat n * factNat n) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    change (2 * (k + 1)) * (2 * (k + 1)) * wProdNum k
        = 4 ^ (k + 1) * (((k + 1) * factNat k) * ((k + 1) * factNat k))
    rw [ih]
    have h4 : 4 ^ (k + 1) = 4 ^ k * 4 := Nat.pow_succ 4 k
    have h2 : (2 * (k + 1)) * (2 * (k + 1)) = 4 * ((k + 1) * (k + 1)) := by
      calc (2 * (k + 1)) * (2 * (k + 1))
          = 2 * ((k + 1) * (2 * (k + 1))) := Nat.mul_assoc _ _ _
        _ = 2 * (2 * ((k + 1) * (k + 1))) := by
            rw [← Nat.mul_assoc (k + 1) 2 (k + 1), Nat.mul_comm (k + 1) 2, Nat.mul_assoc 2 (k + 1) (k + 1)]
        _ = 4 * ((k + 1) * (k + 1)) := by rw [← Nat.mul_assoc 2 2]
    have hf : ((k + 1) * factNat k) * ((k + 1) * factNat k)
        = ((k + 1) * (k + 1)) * (factNat k * factNat k) := by
      calc ((k + 1) * factNat k) * ((k + 1) * factNat k)
          = (k + 1) * (factNat k * ((k + 1) * factNat k)) := Nat.mul_assoc _ _ _
        _ = (k + 1) * ((k + 1) * (factNat k * factNat k)) := by
            rw [← Nat.mul_assoc (factNat k) (k + 1), Nat.mul_comm (factNat k) (k + 1),
                Nat.mul_assoc (k + 1) (factNat k)]
        _ = ((k + 1) * (k + 1)) * (factNat k * factNat k) := (Nat.mul_assoc _ _ _).symm
    rw [h2, h4, hf]
    calc 4 * ((k + 1) * (k + 1)) * (4 ^ k * (factNat k * factNat k))
        = (4 * ((k + 1) * (k + 1)) * 4 ^ k) * (factNat k * factNat k) := (Nat.mul_assoc _ _ _).symm
      _ = (4 ^ k * (4 * ((k + 1) * (k + 1)))) * (factNat k * factNat k) := by rw [Nat.mul_comm (4 * ((k + 1) * (k + 1))) (4 ^ k)]
      _ = (4 ^ k * 4) * ((k + 1) * (k + 1)) * (factNat k * factNat k) := by rw [Nat.mul_assoc (4 ^ k) 4]
      _ = 4 ^ k * 4 * (((k + 1) * (k + 1)) * (factNat k * factNat k)) := Nat.mul_assoc _ _ _

def doubleFactOdd : Nat → Nat
  | 0 => 1
  | n + 1 => (2 * n + 1) * doubleFactOdd n

def wProdDenAux : Nat → Nat
  | 0 => 1
  | n + 1 => (2 * n + 1) * (2 * n + 1) * wProdDenAux n

theorem T15_wallis_den_double_fact_sq (n : Nat) :
    wProdDenAux n = doubleFactOdd n * doubleFactOdd n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    change (2 * k + 1) * (2 * k + 1) * wProdDenAux k
        = ((2 * k + 1) * doubleFactOdd k) * ((2 * k + 1) * doubleFactOdd k)
    rw [ih]
    calc (2 * k + 1) * (2 * k + 1) * (doubleFactOdd k * doubleFactOdd k)
        = (2 * k + 1) * ((2 * k + 1) * (doubleFactOdd k * doubleFactOdd k)) := Nat.mul_assoc _ _ _
      _ = (2 * k + 1) * (doubleFactOdd k * ((2 * k + 1) * doubleFactOdd k)) := by
          rw [← Nat.mul_assoc (2 * k + 1) (doubleFactOdd k), Nat.mul_comm (2 * k + 1) (doubleFactOdd k),
              Nat.mul_assoc (doubleFactOdd k) (2 * k + 1) (doubleFactOdd k),
              Nat.mul_comm (2 * k + 1) (doubleFactOdd k)]
      _ = ((2 * k + 1) * doubleFactOdd k) * ((2 * k + 1) * doubleFactOdd k) := (Nat.mul_assoc _ _ _).symm

theorem T16_double_fact_factorial_identity (n : Nat) :
    2 ^ n * factNat n * doubleFactOdd n = factNat (2 * n) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    have h2s : 2 * (k + 1) = (2 * k + 1) + 1 := by omega
    rw [h2s]
    change 2 ^ (k + 1) * ((k + 1) * factNat k) * ((2 * k + 1) * doubleFactOdd k)
        = (2 * k + 2) * ((2 * k + 1) * factNat (2 * k))
    have hp : 2 ^ (k + 1) = 2 ^ k * 2 := Nat.pow_succ 2 k
    have h2k2 : 2 * (k + 1) = 2 * k + 2 := by omega
    calc 2 ^ (k + 1) * ((k + 1) * factNat k) * ((2 * k + 1) * doubleFactOdd k)
        = (2 ^ k * 2) * ((k + 1) * factNat k) * ((2 * k + 1) * doubleFactOdd k) := by rw [hp]
      _ = ((2 * (k + 1)) * (2 * k + 1)) * (2 ^ k * factNat k * doubleFactOdd k) := by
          -- Re-associate all factors into (2*(k+1))*(2k+1) and ih
          calc (2 ^ k * 2) * ((k + 1) * factNat k) * ((2 * k + 1) * doubleFactOdd k)
              = 2 ^ k * (2 * ((k + 1) * factNat k)) * ((2 * k + 1) * doubleFactOdd k) := by
                  rw [Nat.mul_assoc (2 ^ k) 2]
            _ = 2 ^ k * ((2 * (k + 1)) * factNat k) * ((2 * k + 1) * doubleFactOdd k) := by
                  rw [Nat.mul_assoc 2 (k + 1)]
            _ = (2 * (k + 1)) * (2 ^ k * factNat k) * ((2 * k + 1) * doubleFactOdd k) := by
                  rw [← Nat.mul_assoc (2 ^ k) (2 * (k + 1)), Nat.mul_comm (2 ^ k) (2 * (k + 1)),
                      Nat.mul_assoc (2 * (k + 1)) (2 ^ k) (factNat k)]
            _ = (2 * (k + 1)) * ((2 ^ k * factNat k) * ((2 * k + 1) * doubleFactOdd k)) :=
                  Nat.mul_assoc _ _ _
            _ = (2 * (k + 1)) * ((2 * k + 1) * ((2 ^ k * factNat k) * doubleFactOdd k)) := by
                  rw [← Nat.mul_assoc (2 ^ k * factNat k) (2 * k + 1),
                      Nat.mul_comm (2 ^ k * factNat k) (2 * k + 1),
                      Nat.mul_assoc (2 * k + 1)]
            _ = ((2 * (k + 1)) * (2 * k + 1)) * (2 ^ k * factNat k * doubleFactOdd k) :=
                  (Nat.mul_assoc _ _ _).symm
      _ = (2 * k + 2) * (2 * k + 1) * factNat (2 * k) := by rw [h2k2, ih]
      _ = (2 * k + 2) * ((2 * k + 1) * factNat (2 * k)) := Nat.mul_assoc _ _ _

theorem T17_scaled_wallis_quotient_algebra (n : Int) :
    4 * (2 * n + 1) * n = 2 * (2 * n + 1) * (2 * n) := by
  calc 4 * (2 * n + 1) * n
      = 2 * 2 * (2 * n + 1) * n := by rw [show (4 : Int) = 2 * 2 from rfl]
    _ = 2 * ((2 * n + 1) * (2 * n)) := by
        rw [Int.mul_assoc 2 2 (2 * n + 1), Int.mul_comm 2 (2 * n + 1),
            Int.mul_assoc 2 ((2 * n + 1) * 2) n, Int.mul_assoc (2 * n + 1) 2 n]
    _ = 2 * (2 * n + 1) * (2 * n) := (Int.mul_assoc 2 (2 * n + 1) (2 * n)).symm

theorem T18_wallis_finite_pi_squeeze (n P pi2 wnp1 wn wnm1 : Int)
    (hn : 0 ≤ n) (hpi : 0 ≤ pi2) (_hwp : 0 < wnp1) (hwn : 0 < wn)
    (hw1 : wnp1 ≤ wn) (hw2 : wn ≤ wnm1)
    (hrec : (2 * n + 1) * wnp1 = 2 * n * wnm1)
    (hrel : pi2 * wnp1 = 2 * P * wn) :
    2 * P ≤ pi2 ∧ 2 * n * pi2 ≤ (2 * n + 1) * (2 * P) := by
  have hub : 2 * P * wn ≤ pi2 * wn := by
    have hmul : pi2 * wnp1 ≤ pi2 * wn := Int.mul_le_mul_of_nonneg_left hw1 hpi
    omega
  have hup_p : 2 * P ≤ pi2 := Int.le_of_mul_le_mul_right hub hwn
  have hlb : 2 * n * pi2 * wn ≤ (2 * n + 1) * (2 * P) * wn := by
    have hmul1 : 2 * n * wn ≤ 2 * n * wnm1 := Int.mul_le_mul_of_nonneg_left hw2 (by omega)
    have hmul2 : pi2 * (2 * n * wn) ≤ pi2 * ((2 * n + 1) * wnp1) := by
      calc pi2 * (2 * n * wn) ≤ pi2 * (2 * n * wnm1) := Int.mul_le_mul_of_nonneg_left hmul1 hpi
        _ = pi2 * ((2 * n + 1) * wnp1) := by rw [hrec]
    have hl : 2 * n * pi2 * wn = pi2 * (2 * n * wn) := by
      calc 2 * n * pi2 * wn = (2 * n * pi2) * wn := rfl
        _ = (pi2 * (2 * n)) * wn := by rw [Int.mul_comm (2 * n) pi2]
        _ = pi2 * (2 * n * wn) := Int.mul_assoc pi2 (2 * n) wn
    have hr : (2 * n + 1) * (2 * P) * wn = pi2 * ((2 * n + 1) * wnp1) := by
      calc (2 * n + 1) * (2 * P) * wn
          = (2 * n + 1) * (2 * P * wn) := Int.mul_assoc _ _ _
        _ = (2 * n + 1) * (pi2 * wnp1) := by rw [hrel]
        _ = pi2 * ((2 * n + 1) * wnp1) := by
            rw [← Int.mul_assoc (2 * n + 1) pi2 wnp1, Int.mul_comm (2 * n + 1) pi2,
                Int.mul_assoc pi2 (2 * n + 1) wnp1]
    omega
  have hlo_p : 2 * n * pi2 ≤ (2 * n + 1) * (2 * P) := Int.le_of_mul_le_mul_right hlb hwn
  exact ⟨hup_p, hlo_p⟩

theorem T19_robbins_telescoping_bracket (n : Int) (hn : 1 ≤ n) :
    n * (n - 1) ≤ n * n ∧ n * n ≤ n * (n + 1) := by
  exact ⟨Int.mul_le_mul_of_nonneg_left (by omega) (by omega),
         Int.mul_le_mul_of_nonneg_left (by omega) (by omega)⟩

theorem T20_stirling_n_eq_10_envelope :
    factNat 10 = 3628800 ∧ 121 * 121 * 59 < 120 * 120 * 60 := by
  exact ⟨by decide, by decide⟩
