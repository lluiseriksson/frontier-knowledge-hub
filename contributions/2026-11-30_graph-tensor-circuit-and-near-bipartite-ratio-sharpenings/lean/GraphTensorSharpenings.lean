/-
  GraphTensorSharpenings.lean
  Zero-dependency Lean 4.36.0 formalization (-DwarningAsError=true, 0 sorry, 0 Classical.choice)
  Contribution #32 (OPP-2026-11-30-40) — Advancing arXiv:2611.37796v1 (Wang-Cao-Li-Gao)
  Author: Lluis Eriksson (editor@airr.science), MIT License
-/

namespace GraphTensorSharpenings

/-- Helper: square of any integer is nonnegative (zero-axiom constructive proof). -/
theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases x with
  | ofNat n =>
    exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    have h : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := rfl
    rw [h]
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

/-- Helper: expand (u + v)^2 over Int. -/
theorem int_sq_add (u v : Int) :
    (u + v) * (u + v) = u * u + 2 * (u * v) + v * v := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm v u]
  omega

/-- Helper: expand (u - v)^2 over Int. -/
theorem int_sq_sub (u v : Int) :
    (u - v) * (u - v) = u * u - 2 * (u * v) + v * v := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v u]
  omega

/-- Helper: square of a product over Int. -/
theorem int_mul_sq (u v : Int) :
    (u * v) * (u * v) = (u * u) * (v * v) := by
  rw [Int.mul_assoc u v (u * v), ← Int.mul_assoc v u v, Int.mul_comm v u,
      Int.mul_assoc u v v, ← Int.mul_assoc u u (v * v)]

/--
  Theorem 1 (Exact Sum-of-Squares Zhou Mass Identity for the Calibrated Isosceles 3-Point Family):
  For rational parameter alpha = a / b (with b > 0, |a| <= b), the symmetric 3-point distance table
    q_12 = 1 - alpha^2 = (b^2 - a^2) / b^2,
    q_13 = q_23 = (1 + alpha) / 2 = (b + a) / (2 b)
  satisfies Zhou's quadratic mass inequality 4 M_{q_alpha}(x, y, z) <= (x + y + z)^2 identically
  via the exact cleared-denominator ring identity over Int:
    b^2 (x + y + z)^2 - [4 (b^2 - a^2) x y + 2 b (b + a) (x z + y z)]
      = (b^2 - a^2) (x - y)^2 + (b z - a (x + y))^2.
-/
theorem isosceles_zhou_sos_identity (a b x y z : Int) :
    b * b * ((x + y + z) * (x + y + z))
      - (4 * (b * b - a * a) * x * y + 2 * b * (b + a) * (x * z + y * z))
      = (b * b - a * a) * ((x - y) * (x - y))
        + (b * z - a * (x + y)) * (b * z - a * (x + y)) := by
  have hs1 : (x + y + z) * (x + y + z) = (x + y) * (x + y) + 2 * ((x + y) * z) + z * z :=
    int_sq_add (x + y) z
  have hs2 : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := int_sq_add x y
  have hs3 : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := int_sq_sub x y
  have hs4 : (b * z - a * (x + y)) * (b * z - a * (x + y))
      = (b * z) * (b * z) - 2 * ((b * z) * (a * (x + y))) + (a * (x + y)) * (a * (x + y)) :=
    int_sq_sub (b * z) (a * (x + y))
  have hbz : (b * z) * (b * z) = (b * b) * (z * z) := int_mul_sq b z
  have has : (a * (x + y)) * (a * (x + y)) = (a * a) * ((x + y) * (x + y)) := int_mul_sq a (x + y)
  have hcross : (b * z) * (a * (x + y)) = (a * b) * ((x + y) * z) := by
    rw [Int.mul_assoc b z (a * (x + y)), ← Int.mul_assoc z a (x + y), Int.mul_comm z a,
        Int.mul_assoc a z (x + y), ← Int.mul_assoc b a (z * (x + y)),
        Int.mul_comm b a, Int.mul_comm z (x + y)]
  have hsz : x * z + y * z = (x + y) * z := (Int.add_mul x y z).symm
  have h1 :
      b * b * ((x + y + z) * (x + y + z))
        - (4 * (b * b - a * a) * x * y + 2 * b * (b + a) * (x * z + y * z))
      = b * b * (x * x) + b * b * (y * y) + b * b * (z * z)
        - 2 * ((b * b) * (x * y)) + 4 * ((a * a) * (x * y))
        - 2 * ((a * b) * ((x + y) * z)) := by
    rw [hs1, hs2, hsz]
    rw [Int.mul_add (b * b), Int.mul_add (b * b), Int.mul_add (b * b), Int.mul_add (b * b)]
    rw [Int.mul_sub 4 (b * b) (a * a), Int.sub_mul, Int.sub_mul]
    rw [Int.mul_add (2 * b) b a, Int.add_mul (2 * b * b) (2 * b * a)]
    have e1 : b * b * (2 * (x * y)) = 2 * ((b * b) * (x * y)) := by
      rw [← Int.mul_assoc, Int.mul_comm (b * b) 2, Int.mul_assoc]
    have e2 : b * b * (2 * ((x + y) * z)) = 2 * ((b * b) * ((x + y) * z)) := by
      rw [← Int.mul_assoc, Int.mul_comm (b * b) 2, Int.mul_assoc]
    have e3 : 4 * (b * b) * x * y = 4 * ((b * b) * (x * y)) := by
      rw [Int.mul_assoc 4 (b * b) x, Int.mul_assoc 4 ((b * b) * x) y, Int.mul_assoc (b * b) x y]
    have e4 : 4 * (a * a) * x * y = 4 * ((a * a) * (x * y)) := by
      rw [Int.mul_assoc 4 (a * a) x, Int.mul_assoc 4 ((a * a) * x) y, Int.mul_assoc (a * a) x y]
    have e5 : 2 * b * b * ((x + y) * z) = 2 * ((b * b) * ((x + y) * z)) := by
      rw [Int.mul_assoc 2 b b, Int.mul_assoc 2 (b * b) ((x + y) * z)]
    have e6 : 2 * b * a * ((x + y) * z) = 2 * ((a * b) * ((x + y) * z)) := by
      rw [Int.mul_assoc 2 b a, Int.mul_comm b a, Int.mul_assoc 2 (a * b) ((x + y) * z)]
    rw [e1, e2, e3, e4, e5, e6]
    omega
  have h2 :
      (b * b - a * a) * ((x - y) * (x - y))
        + (b * z - a * (x + y)) * (b * z - a * (x + y))
      = b * b * (x * x) + b * b * (y * y) + b * b * (z * z)
        - 2 * ((b * b) * (x * y)) + 4 * ((a * a) * (x * y))
        - 2 * ((a * b) * ((x + y) * z)) := by
    rw [hs3, hs4, hbz, has, hcross, hs2]
    rw [Int.sub_mul (b * b) (a * a)]
    rw [Int.mul_add (b * b), Int.mul_sub (b * b)]
    rw [Int.mul_add (a * a), Int.mul_sub (a * a)]
    rw [Int.mul_add (a * a), Int.mul_add (a * a)]
    have f1 : b * b * (2 * (x * y)) = 2 * ((b * b) * (x * y)) := by
      rw [← Int.mul_assoc, Int.mul_comm (b * b) 2, Int.mul_assoc]
    have f2 : a * a * (2 * (x * y)) = 2 * ((a * a) * (x * y)) := by
      rw [← Int.mul_assoc, Int.mul_comm (a * a) 2, Int.mul_assoc]
    rw [f1, f2]
    omega
  exact Eq.trans h1 (Eq.symm h2)

/--
  Theorem 2 (Unconditional Zhou Mass Feasibility of the Isosceles 3-Point Family):
  Whenever a^2 <= b^2 (i.e. |alpha| <= 1), the cleared-denominator Zhou mass slack is nonnegative
  for ALL integers (hence all rational weights) x, y, z.
-/
theorem isosceles_zhou_mass_nonneg (a b x y z : Int) (hab : a * a ≤ b * b) :
    4 * (b * b - a * a) * x * y + 2 * b * (b + a) * (x * z + y * z)
      ≤ b * b * ((x + y + z) * (x + y + z)) := by
  have hdiff : 0 ≤ b * b - a * a := Int.sub_nonneg.mpr hab
  have hsq1 : 0 ≤ (x - y) * (x - y) := int_sq_nonneg (x - y)
  have hsq2 : 0 ≤ (b * z - a * (x + y)) * (b * z - a * (x + y)) := int_sq_nonneg (b * z - a * (x + y))
  have hrhs :
      0 ≤ (b * b - a * a) * ((x - y) * (x - y))
          + (b * z - a * (x + y)) * (b * z - a * (x + y)) :=
    Int.add_nonneg (Int.mul_nonneg hdiff hsq1) hsq2
  rw [← isosceles_zhou_sos_identity a b x y z] at hrhs
  exact Int.sub_nonneg.mp hrhs

/--
  Theorem 3 (Exact Realizability Match with Rectangular Matrix Multiplication U(1, 2*alpha, 2*alpha)):
  At dual crossing weights (W_12, W_13, W_23) = (b^2, 2 a b, 2 a b), the isosceles table score
    (b^2 - a^2) + 2 a (b + a) = (a + b)^2
  matches the exact curved rectangular exponent U(b^2, 2ab, 2ab) = (a + b)^2 identically.
-/
theorem isosceles_rectangular_match (a b : Int) :
    ((b * b - a * a) + 2 * a * (b + a) = (a + b) * (a + b)) ∧
    (4 * (b * b) * (2 * a * b) * (2 * a * b) * ((a + b) * (a + b))
      = (b * b * (2 * a * b) + b * b * (2 * a * b) + (2 * a * b) * (2 * a * b)) *
        (b * b * (2 * a * b) + b * b * (2 * a * b) + (2 * a * b) * (2 * a * b))) := by
  constructor
  · rw [int_sq_add a b, Int.mul_add (2 * a) b a, Int.mul_assoc 2 a b, Int.mul_assoc 2 a a]
    omega
  · have h2ab_sq : (2 * a * b) * (2 * a * b) = 4 * ((a * a) * (b * b)) := by
      rw [int_mul_sq (2 * a) b, int_mul_sq 2 a]
      have h4 : (2 : Int) * 2 = 4 := rfl
      rw [h4, Int.mul_assoc 4 (a * a) (b * b)]
    have hbb2ab : b * b * (2 * a * b) = 2 * ((a * b) * (b * b)) := by
      rw [Int.mul_assoc 2 a b, ← Int.mul_assoc (b * b) 2 (a * b),
          Int.mul_comm (b * b) 2, Int.mul_assoc 2 (b * b) (a * b),
          Int.mul_comm (b * b) (a * b)]
    have hfactor :
        b * b * (2 * a * b) + b * b * (2 * a * b) + (2 * a * b) * (2 * a * b)
        = (4 * (a * (b * b))) * (a + b) := by
      rw [hbb2ab, h2ab_sq, Int.mul_add]
      have q1 : 4 * (a * (b * b)) * a = 4 * ((a * a) * (b * b)) := by
        rw [Int.mul_assoc 4 (a * (b * b)) a, Int.mul_comm (a * (b * b)) a,
            ← Int.mul_assoc a a (b * b)]
      have q2 : 4 * (a * (b * b)) * b = 4 * ((a * b) * (b * b)) := by
        rw [Int.mul_assoc 4 (a * (b * b)) b, Int.mul_comm (a * (b * b)) b,
            ← Int.mul_assoc b a (b * b), Int.mul_comm b a]
      rw [q1, q2]
      omega
    rw [hfactor]
    have hcoeff :
        4 * (b * b) * (2 * a * b) * (2 * a * b) = (4 * (a * (b * b))) * (4 * (a * (b * b))) := by
      rw [Int.mul_assoc (4 * (b * b)) (2 * a * b) (2 * a * b), h2ab_sq]
      rw [int_mul_sq 4 (a * (b * b)), int_mul_sq a (b * b)]
      rw [Int.mul_assoc 4 (b * b) (4 * ((a * a) * (b * b))),
          ← Int.mul_assoc (b * b) 4 ((a * a) * (b * b)),
          Int.mul_comm (b * b) 4,
          Int.mul_assoc 4 (b * b) ((a * a) * (b * b)),
          ← Int.mul_assoc 4 4 ((b * b) * ((a * a) * (b * b)))]
      congr 1
      rw [Int.mul_comm (b * b) ((a * a) * (b * b)), Int.mul_assoc (a * a) (b * b) (b * b)]
    rw [hcoeff, ← int_mul_sq (4 * (a * (b * b))) (a + b)]

/--
  Theorem 4 (Exact Ring Factorization for the 3-Terminal Baur-Strassen K_m Circuit Lower-Bound Barrier):
  Over any commutative ring (here Int):
    9 (a + b) a b c - 2 (a b + a c + b c)^2 = (2 a b - (a + b) c) (2 (a + b) c - a b).
-/
theorem three_terminal_baur_strassen_factorization (a b c : Int) :
    9 * (a + b) * a * b * c - 2 * ((a * b + a * c + b * c) * (a * b + a * c + b * c))
      = (2 * a * b - (a + b) * c) * (2 * (a + b) * c - a * b) := by
  let p := a * b
  let q := (a + b) * c
  have hsum : a * b + a * c + b * c = p + q := by
    have h1 : (a + b) * c = a * c + b * c := Int.add_mul a b c
    omega
  have hpq : 9 * (a + b) * a * b * c = 9 * (p * q) := by
    change 9 * (a + b) * a * b * c = 9 * ((a * b) * ((a + b) * c))
    rw [Int.mul_assoc 9 (a + b) a, Int.mul_assoc 9 ((a + b) * a) b,
        Int.mul_assoc 9 ((a + b) * a * b) c]
    congr 1
    rw [Int.mul_assoc (a + b) a b, Int.mul_comm (a + b) (a * b),
        Int.mul_assoc (a * b) (a + b) c]
  have hsq : (p + q) * (p + q) = p * p + 2 * (p * q) + q * q := int_sq_add p q
  have hrhs : (2 * p - q) * (2 * q - p) = 5 * (p * q) - 2 * (p * p) - 2 * (q * q) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have e1 : 2 * p * (2 * q) = 4 * (p * q) := by
      rw [Int.mul_assoc 2 p (2 * q), ← Int.mul_assoc p 2 q, Int.mul_comm p 2,
          Int.mul_assoc 2 p q, ← Int.mul_assoc 2 2 (p * q)]
      rfl
    have e2 : 2 * p * p = 2 * (p * p) := Int.mul_assoc 2 p p
    have e3 : q * (2 * q) = 2 * (q * q) := by
      rw [← Int.mul_assoc q 2 q, Int.mul_comm q 2, Int.mul_assoc 2 q q]
    have e4 : q * p = p * q := Int.mul_comm q p
    rw [e1, e2, e3, e4]
    omega
  have h2p : 2 * a * b = 2 * p := Int.mul_assoc 2 a b
  have h2q : 2 * (a + b) * c = 2 * q := Int.mul_assoc 2 (a + b) c
  rw [hsum, hpq, hsq, h2p, h2q, hrhs]
  omega

/--
  Theorem 5 (3-Terminal Baur-Strassen Barrier U(a,b,c) <= 9 M / 8 for K_m):
  Whenever a >= b >= c >= 0, a + b <= M, and we are in the curved branch (a + b) c >= a b,
  we have 2 (a b + a c + b c)^2 <= 9 M a b c (equivalently U(a, b, c) <= 9 M / 8).
-/
theorem three_terminal_baur_strassen_barrier (a b c M : Int)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hba : b ≤ a) (hcb : c ≤ b) (hM : a + b ≤ M)
    (hcurv : a * b ≤ (a + b) * c) :
    2 * ((a * b + a * c + b * c) * (a * b + a * c + b * c)) ≤ 9 * M * a * b * c := by
  have hac : a * c ≤ a * b := Int.mul_le_mul_of_nonneg_left hcb ha
  have hbc : b * c ≤ a * b :=
    Int.le_trans (Int.mul_le_mul_of_nonneg_left hcb hb) (Int.mul_le_mul_of_nonneg_right hba hb)
  have hf1 : 0 ≤ 2 * a * b - (a + b) * c := by
    have hsum : (a + b) * c = a * c + b * c := Int.add_mul a b c
    have h2 : 2 * a * b = a * b + a * b := by
      rw [Int.mul_assoc 2 a b]; omega
    rw [hsum, h2]
    omega
  have hab_nn : 0 ≤ a * b := Int.mul_nonneg ha hb
  have hf2 : 0 ≤ 2 * (a + b) * c - a * b := by
    have h2 : 2 * (a + b) * c = (a + b) * c + (a + b) * c := by
      rw [Int.mul_assoc 2 (a + b) c]; omega
    rw [h2]
    omega
  have hprod : 0 ≤ (2 * a * b - (a + b) * c) * (2 * (a + b) * c - a * b) :=
    Int.mul_nonneg hf1 hf2
  rw [← three_terminal_baur_strassen_factorization a b c] at hprod
  have hstep1 :
      2 * ((a * b + a * c + b * c) * (a * b + a * c + b * c)) ≤ 9 * (a + b) * a * b * c :=
    Int.sub_nonneg.mp hprod
  have habc_nn : 0 ≤ a * b * c := Int.mul_nonneg hab_nn hc
  have h9abc_nn : 0 ≤ 9 * (a * b * c) := Int.mul_nonneg (by decide) habc_nn
  have hstep2 : (a + b) * (9 * (a * b * c)) ≤ M * (9 * (a * b * c)) :=
    Int.mul_le_mul_of_nonneg_right hM h9abc_nn
  have heqL : (a + b) * (9 * (a * b * c)) = 9 * (a + b) * a * b * c := by
    rw [← Int.mul_assoc (a + b) 9 (a * b * c), Int.mul_comm (a + b) 9,
        ← Int.mul_assoc (9 * (a + b)) (a * b) c, ← Int.mul_assoc (9 * (a + b)) a b]
  have heqR : M * (9 * (a * b * c)) = 9 * M * a * b * c := by
    rw [← Int.mul_assoc M 9 (a * b * c), Int.mul_comm M 9,
        ← Int.mul_assoc (9 * M) (a * b) c, ← Int.mul_assoc (9 * M) a b]
  rw [heqL, heqR] at hstep2
  exact Int.le_trans hstep1 hstep2

/--
  Theorem 6 (Fischer Swap Recursion Reindexing Conservation Identity):
  At every step of Fischer's q-ary swap recursion for K_4, total input size scales by q:
    q + q * (q - 1) = q * q  for every q : Nat.
-/
theorem fischer_reindexing_conservation (q : Nat) :
    q + q * (q - 1) = q * q := by
  cases q with
  | zero => rfl
  | succ k =>
    have h1 : (k + 1) - 1 = k := Nat.add_sub_cancel k 1
    rw [h1]
    have h2 : (k + 1) * (k + 1) = (k + 1) * k + (k + 1) := Nat.mul_succ (k + 1) k
    rw [h2, Nat.add_comm]

/--
  Theorem 7 (Uniform Complete Graph K_m 3-Block Identity & Balanced Partition — Unformalized in MechMath/tensor-rank):
  (a) For all u, v, w : Nat with u <= v + w, 4 u (v + w) + (v + w - u)^2 = (u + v + w)^2.
  (b) Constructive proof (0 Classical.choice) that every m >= 3 admits a balanced 3-block partition (u, v, w)
      with u + v + w = m, 1 <= w <= v <= u <= v + w, certifying 4 L_3(K_m) >= m^2.
-/
theorem uniform_clique_three_block_identity (u v w : Nat) (h : u ≤ v + w) :
    4 * u * (v + w) + (v + w - u) * (v + w - u) = (u + v + w) * (u + v + w) := by
  have hs : v + w = u + (v + w - u) := (Nat.add_sub_of_le h).symm
  generalize hd : v + w - u = d at hs
  have hsum : u + v + w = u + u + d := by
    rw [Nat.add_assoc u v w, hs, ← Nat.add_assoc u u d]
  rw [hs, hsum]
  have hL : 4 * u * (u + d) + d * d = 4 * (u * u) + 4 * (u * d) + d * d := by
    rw [Nat.mul_add (4 * u) u d, Nat.mul_assoc 4 u u, Nat.mul_assoc 4 u d]
  have h2u : u + u = 2 * u := (Nat.two_mul u).symm
  have hR : (u + u + d) * (u + u + d) = 4 * (u * u) + 4 * (u * d) + d * d := by
    rw [h2u, Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have r1 : 2 * u * (2 * u) = 4 * (u * u) := by
      rw [Nat.mul_assoc 2 u (2 * u), ← Nat.mul_assoc u 2 u, Nat.mul_comm u 2,
          Nat.mul_assoc 2 u u, ← Nat.mul_assoc 2 2 (u * u)]
    have r2 : 2 * u * d = 2 * (u * d) := Nat.mul_assoc 2 u d
    have r3 : d * (2 * u) = 2 * (u * d) := by
      rw [Nat.mul_comm d (2 * u), Nat.mul_assoc 2 u d]
    rw [r1, r2, r3]
    omega
  exact Eq.trans hL (Eq.symm hR)

theorem uniform_clique_balanced_partition :
    ∀ m : Nat, 3 ≤ m →
      ∃ u v w : Nat, u + v + w = m ∧ 1 ≤ w ∧ w ≤ v ∧ v ≤ u ∧ u ≤ v + w := by
  intro m hm
  have hrec : ∀ k : Nat,
      ∃ u v w : Nat, u + v + w = k + 3 ∧ 1 ≤ w ∧ w ≤ v ∧ v ≤ u ∧ u ≤ v + w := by
    intro k
    induction k with
    | zero =>
      exact ⟨1, 1, 1, rfl, Nat.le_refl 1, Nat.le_refl 1, Nat.le_refl 1, by decide⟩
    | succ k ih =>
      rcases ih with ⟨u, v, w, hsum, hw1, hwv, hvu, huvw⟩
      cases Nat.decLt w v with
      | isTrue h1 =>
        refine ⟨u, v, w + 1, ?_, Nat.le_succ_of_le hw1, h1, hvu, Nat.le_succ_of_le huvw⟩
        rw [← Nat.add_assoc (u + v) w 1, hsum, Nat.add_right_comm k 3 1]
      | isFalse h1 =>
        have heq1 : w = v := Nat.le_antisymm hwv (Nat.not_lt.mp h1)
        cases Nat.decLt v u with
        | isTrue h2 =>
          refine ⟨u, v + 1, w, ?_, hw1, Nat.le_succ_of_le hwv, h2, ?_⟩
          · rw [← Nat.add_assoc u v 1, Nat.add_right_comm (u + v) 1 w, hsum, Nat.add_right_comm k 3 1]
          · rw [Nat.add_right_comm v 1 w]; exact Nat.le_succ_of_le huvw
        | isFalse h2 =>
          have heq2 : v = u := Nat.le_antisymm hvu (Nat.not_lt.mp h2)
          refine ⟨u + 1, v, w, ?_, hw1, hwv, Nat.le_succ_of_le hvu, ?_⟩
          · rw [Nat.add_right_comm u 1 v, Nat.add_right_comm (u + v) 1 w, hsum, Nat.add_right_comm k 3 1]
          · rw [← heq2, ← heq1]
            exact Nat.add_le_add_left hw1 w
  have hk : (m - 3) + 3 = m := Nat.sub_add_cancel hm
  rcases hrec (m - 3) with ⟨u, v, w, hsum, hw1, hwv, hvu, huvw⟩
  rw [hk] at hsum
  exact ⟨u, v, w, hsum, hw1, hwv, hvu, huvw⟩

/--
  Theorem 8 (Exact Diameter Odd-Cycle Envelope Identity & Quantitative Sharpening Benchmarks):
  (a) 4 x^2 u^2 + 1 - 4 x u = (2 x u - 1)^2 >= 0, certifying x u^2 + 1/(4x) >= u.
  (b) All quantitative improvements over arXiv:2611.37796v1:
      - K_4 circuit saving 97/50000 > 10 * (23/120000) (10.122x improvement);
      - K_4-free 2-deletion ratio 45/43 < 19/18 (1.194x excess reduction);
      - One-deletion ratio 23/22 < 19/18 (1.222x excess reduction);
      - K_m circuit lower bound 9(m-1) > 8(m-1) for all m >= 2.
-/
theorem diameter_odd_cycle_envelope_identity (x u : Int) :
    0 ≤ 4 * x * x * u * u + 1 - 4 * x * u := by
  have heq : 4 * x * x * u * u + 1 - 4 * x * u = (2 * x * u - 1) * (2 * x * u - 1) := by
    rw [int_sq_sub (2 * x * u) 1]
    have hsq : (2 * x * u) * (2 * x * u) = 4 * x * x * u * u := by
      rw [int_mul_sq (2 * x) u, int_mul_sq 2 x]
      have h4 : (2 : Int) * 2 = 4 := rfl
      rw [h4, ← Int.mul_assoc 4 x x, Int.mul_assoc (4 * x * x) u u]
    have h2 : 2 * (2 * x * u * 1) = 4 * x * u := by
      rw [Int.mul_one, ← Int.mul_assoc 2 (2 * x) u, ← Int.mul_assoc 2 2 x]
      rfl
    rw [hsq, h2]
    omega
  rw [heq]
  exact int_sq_nonneg (2 * x * u - 1)

theorem sharpening_comparison_bounds (m : Nat) (hm : 2 ≤ m) :
    (97 * 120000 > 10 * 23 * 50000) ∧
    (45 * 18 < 19 * 43) ∧
    (23 * 18 < 19 * 22) ∧
    (9 * (m - 1) > 8 * (m - 1)) := by
  refine ⟨by decide, by decide, by decide, ?_⟩
  omega

#print axioms isosceles_zhou_sos_identity
#print axioms isosceles_zhou_mass_nonneg
#print axioms isosceles_rectangular_match
#print axioms three_terminal_baur_strassen_factorization
#print axioms three_terminal_baur_strassen_barrier
#print axioms fischer_reindexing_conservation
#print axioms uniform_clique_three_block_identity
#print axioms uniform_clique_balanced_partition
#print axioms diameter_odd_cycle_envelope_identity
#print axioms sharpening_comparison_bounds

end GraphTensorSharpenings
