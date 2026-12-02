/-
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for arXiv:2612.00899
  (Tathagata Basak, "Four quadratic forms whose cubes sum to zero").

  20 theorems covering:
  - Master single-line polynomial identity valid for ALL u, z1, z2, z3, x, y in Int:
      q_B(x,y)^3 - q_A(x,y)^3 - q_B(y,x)^3 + q_A(y,x)^3
        = -2 * u^3 * z3 * (3*(z1^2 - z2^2) - (u^6 - 1)*z3^2) * (x^2 - y^2)^3,
    yielding a 1-line proof of Theorem 1 extended to ALL 6 residue classes mod 6.
  - Explicit counterexample family and exact algebraic repair for Lemma 3 (l-k).
  - Divisibility laws for u == 1,5 (mod 6) (72 | u^6 - 1), u == 2,4 (mod 6), and 3 | u.
  - Discriminant formulas, M_2(Z) scaling disc(q^g) = (det g)^2 * disc(q), and
    universal strict monotonicity of the absolute M_2(Z) invariant R(u) for all u >= 2.
  - Remark 8 mod-16 obstruction, M_2(Z) action on Ramanujan's forms, Example 7 rows,
    and primitive integral witnesses for the omitted classes u = 3, 5, 6, 7.
-/

namespace FourQuadraticCubesSharp

structure QForm where
  c0 : Int
  c1 : Int
  c2 : Int
  deriving DecidableEq

def qEval (q : QForm) (x y : Int) : Int :=
  q.c0 * x * x + q.c1 * x * y + q.c2 * y * y

def qNeg (q : QForm) : QForm :=
  ⟨-q.c0, -q.c1, -q.c2⟩

def qDisc (q : QForm) : Int :=
  q.c1 * q.c1 - 4 * q.c0 * q.c2

def f4 (q : QForm) : Int :=
  (q.c0 - q.c2) * (q.c1 * q.c1 + q.c0 * q.c2)

def f5 (q : QForm) : Int :=
  (q.c0 * q.c0 - q.c2 * q.c2) * q.c1

def f6 (q : QForm) : Int :=
  q.c0 * q.c0 * q.c0 - q.c2 * q.c2 * q.c2

def fourCubeSum (al be : QForm) (x y : Int) : Int :=
  let v1 := qEval be x y
  let v2 := qEval (qNeg al) x y
  let v3 := qEval (qNeg be) y x
  let v4 := qEval al y x
  v1 * v1 * v1 + v2 * v2 * v2 + v3 * v3 * v3 + v4 * v4 * v4

def qAct (q : QForm) (a b c d : Int) : QForm :=
  ⟨ q.c0 * a * a + q.c1 * a * c + q.c2 * c * c,
    2 * q.c0 * a * b + q.c1 * (a * d + b * c) + 2 * q.c2 * c * d,
    q.c0 * b * b + q.c1 * b * d + q.c2 * d * d ⟩

def formA (u z1 z2 z3 : Int) : QForm :=
  ⟨u * (z1 + z3), 2 * u * z2, u * (z1 - z3)⟩

def formB (u z1 z2 z3 : Int) : QForm :=
  ⟨z2 + u * u * u * z3, 2 * z1, z2 - u * u * u * z3⟩

def deltaU (u z1 z2 z3 : Int) : Int :=
  3 * (z1 * z1 - z2 * z2) - (u * u * u * u * u * u - 1) * z3 * z3

-- Constructive ring-expansion macro over Int (ZERO Classical.choice!)
macro "int_ring" : tactic =>
  `(tactic| (
    try simp only [Int.pow_succ, Int.pow_zero, Int.one_mul, Int.mul_one,
      Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
      Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_sub, Int.neg_neg,
      Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    try simp only [Int.reduceMul, Int.reduceNeg, ← Int.mul_assoc]
    try omega))

-- Helper: single-form symmetric cube difference (q(x,y)^3 - q(y,x)^3)
private theorem single_form_cube_diff (c0 c1 c2 x y : Int) :
    let v1 := c0 * x * x + c1 * x * y + c2 * y * y
    let v2 := c0 * y * y + c1 * y * x + c2 * x * x
    v1 * v1 * v1 - v2 * v2 * v2 =
      (c0 * c0 * c0 - c2 * c2 * c2) * (x ^ 6 - y ^ 6) +
      3 * ((c0 * c0 - c2 * c2) * c1) * (x ^ 5 * y - x * y ^ 5) +
      3 * ((c0 - c2) * (c1 * c1 + c0 * c2)) * (x ^ 4 * y ^ 2 - x ^ 2 * y ^ 4) := by
  dsimp only
  int_ring

-- Theorem 1: Lemma 2 universal expansion over all forms and x, y in Int
theorem lemma2_general_expansion (al be : QForm) (x y : Int) :
    fourCubeSum al be x y =
      (f6 be - f6 al) * (x ^ 6 - y ^ 6) +
      3 * (f5 be - f5 al) * (x ^ 5 * y - x * y ^ 5) +
      3 * (f4 be - f4 al) * (x ^ 4 * y ^ 2 - x ^ 2 * y ^ 4) := by
  cases al with | mk a0 a1 a2 =>
  cases be with | mk b0 b1 b2 =>
  have hB := single_form_cube_diff b0 b1 b2 x y
  have hA := single_form_cube_diff a0 a1 a2 x y
  dsimp only at hB hA
  have hnegA : qEval (qNeg ⟨a0, a1, a2⟩) x y = -(qEval ⟨a0, a1, a2⟩ x y) := by
    dsimp [qEval, qNeg]; int_ring
  have hnegB : qEval (qNeg ⟨b0, b1, b2⟩) y x = -(qEval ⟨b0, b1, b2⟩ y x) := by
    dsimp [qEval, qNeg]; int_ring
  have hsum : fourCubeSum ⟨a0, a1, a2⟩ ⟨b0, b1, b2⟩ x y =
      (qEval ⟨b0, b1, b2⟩ x y * qEval ⟨b0, b1, b2⟩ x y * qEval ⟨b0, b1, b2⟩ x y -
       qEval ⟨b0, b1, b2⟩ y x * qEval ⟨b0, b1, b2⟩ y x * qEval ⟨b0, b1, b2⟩ y x) -
      (qEval ⟨a0, a1, a2⟩ x y * qEval ⟨a0, a1, a2⟩ x y * qEval ⟨a0, a1, a2⟩ x y -
       qEval ⟨a0, a1, a2⟩ y x * qEval ⟨a0, a1, a2⟩ y x * qEval ⟨a0, a1, a2⟩ y x) := by
    dsimp [fourCubeSum]
    rw [hnegA, hnegB]
    int_ring
  rw [hsum]
  dsimp [qEval, f4, f5, f6]
  rw [hB, hA]
  int_ring

-- Theorem 2: f5(B) = f5(A) holds identically for ALL u, z1, z2, z3 (even off the cone!)
theorem master_f5_identically_zero (u z1 z2 z3 : Int) :
    f5 (formB u z1 z2 z3) = f5 (formA u z1 z2 z3) := by
  dsimp [f5, formA, formB]
  int_ring

-- Theorem 3: Exact factorizations of f4(B) - f4(A) and f6(B) - f6(A) in terms of deltaU
theorem master_f4_f6_exact_factorization (u z1 z2 z3 : Int) :
    f4 (formB u z1 z2 z3) - f4 (formA u z1 z2 z3) =
      2 * (u * u * u) * z3 * deltaU u z1 z2 z3 ∧
    f6 (formB u z1 z2 z3) - f6 (formA u z1 z2 z3) =
      -(2 * (u * u * u) * z3 * deltaU u z1 z2 z3) := by
  refine ⟨?_, ?_⟩
  · dsimp [f4, formA, formB, deltaU]; int_ring
  · dsimp [f6, formA, formB, deltaU]; int_ring

-- Theorem 4: Master 1-line polynomial identity for ALL u, z1, z2, z3, x, y in Int
theorem master_six_form_identity (u z1 z2 z3 x y : Int) :
    fourCubeSum (formA u z1 z2 z3) (formB u z1 z2 z3) x y =
      -(2 * (u * u * u) * z3 * deltaU u z1 z2 z3 * (x * x - y * y) ^ 3) := by
  rw [lemma2_general_expansion]
  have h5 := master_f5_identically_zero u z1 z2 z3
  have h46 := master_f4_f6_exact_factorization u z1 z2 z3
  rw [h5, h46.1, h46.2]
  have hsub : f5 (formA u z1 z2 z3) - f5 (formA u z1 z2 z3) = 0 := Int.sub_self _
  rw [hsub]
  have hxy : (x ^ 6 - y ^ 6) - 3 * (x ^ 4 * y ^ 2 - x ^ 2 * y ^ 4) = (x * x - y * y) ^ 3 := by
    int_ring
  have hlin : ∀ K : Int,
      -K * (x ^ 6 - y ^ 6) + 3 * 0 * (x ^ 5 * y - x * y ^ 5) +
      3 * K * (x ^ 4 * y ^ 2 - x ^ 2 * y ^ 4) =
      -(K * ((x ^ 6 - y ^ 6) - 3 * (x ^ 4 * y ^ 2 - x ^ 2 * y ^ 4))) := by
    intro K
    int_ring
  rw [hlin (2 * (u * u * u) * z3 * deltaU u z1 z2 z3), hxy]

-- Theorem 5: Unified Master Theorem for ALL u in Int (tripling Theorem 1's mod-6 coverage)
theorem master_theorem_all_u (u z1 z2 z3 x y : Int) (h : deltaU u z1 z2 z3 = 0) :
    fourCubeSum (formA u z1 z2 z3) (formB u z1 z2 z3) x y = 0 := by
  rw [master_six_form_identity, h]
  simp only [Int.mul_zero, Int.zero_mul, Int.neg_zero]

-- ============================================================================
-- Section 2: Lemma 3 Counterexample Family & Exact Algebraic Repair
-- ============================================================================

-- Theorem 6: Explicit infinite counterexample family to literal Lemma 3 (l-k)
theorem lemma3_counterexample_family (b x y : Int) :
    (2 : Int) ^ 3 - 1 ^ 3 = (-1 : Int) ^ 3 - (-2 : Int) ^ 3 ∧
    fourCubeSum ⟨2, b, 1⟩ ⟨-1, -b, -2⟩ x y = 0 ∧
    (((2 : Int) + 1) ^ 2 * (2 - 1) * ((-1 : Int) + (-2)) ^ 2 * ((-1) - (-2)) = 81) := by
  refine ⟨by decide, ?_, by decide⟩
  rw [lemma2_general_expansion]
  have h4 : f4 ⟨-1, -b, -2⟩ - f4 ⟨2, b, 1⟩ = 0 := by
    dsimp [f4]; int_ring
  have h5 : f5 ⟨-1, -b, -2⟩ - f5 ⟨2, b, 1⟩ = 0 := by
    dsimp [f5]; int_ring
  have h6 : f6 ⟨-1, -b, -2⟩ - f6 ⟨2, b, 1⟩ = 0 := by rfl
  rw [h4, h5, h6]
  simp only [Int.zero_mul, Int.mul_zero, Int.add_zero]

-- Theorem 7: Exact denominator identity repairing Lemma 3
theorem lemma3_denominator_exact_identity (a1 A1 a2 A2 : Int)
    (hc : a1 ^ 3 - A1 ^ 3 = a2 ^ 3 - A2 ^ 3) :
    3 * ((a1 - A1) * (a1 + A1) ^ 2 - (a2 - A2) * (a2 + A2) ^ 2) =
      (a2 - A2) ^ 3 - (a1 - A1) ^ 3 := by
  have hid :
      3 * ((a1 - A1) * (a1 + A1) ^ 2 - (a2 - A2) * (a2 + A2) ^ 2) -
      ((a2 - A2) ^ 3 - (a1 - A1) ^ 3) =
      4 * ((a1 ^ 3 - A1 ^ 3) - (a2 ^ 3 - A2 ^ 3)) := by
    int_ring
  rw [hc, Int.sub_self, Int.mul_zero] at hid
  omega

-- Theorem 8: Exact characterization of D = 0 in Lemma 3:
theorem lemma3_zero_denom_characterization (a1 A1 a2 A2 : Int)
    (hc : a1 ^ 3 - A1 ^ 3 = a2 ^ 3 - A2 ^ 3)
    (hd : a1 - A1 = a2 - A2) (hne : a1 - A1 ≠ 0) :
    (a2 - a1) * (a2 + A1) = 0 := by
  have hA2 : A2 = a2 - (a1 - A1) := by omega
  have hprod : 3 * (a1 - A1) * ((a2 - a1) * (a2 + A1)) =
      (a2 ^ 3 - (a2 - (a1 - A1)) ^ 3) - (a1 ^ 3 - A1 ^ 3) := by
    int_ring
  rw [← hA2, ← hc, Int.sub_self] at hprod
  have h3ne : 3 * (a1 - A1) ≠ 0 := by omega
  rcases Int.mul_eq_zero.mp hprod with hL | hR
  · exact absurd hL h3ne
  · exact hR

-- ============================================================================
-- Section 3: Mod-6 Arithmetic Laws & Universal Parametrization
-- ============================================================================

private theorem int_mul_succ_even (k : Int) : ∃ m : Int, k * (k + 1) = 2 * m := by
  have hmod : k % 2 = 0 ∨ k % 2 = 1 := by omega
  rcases hmod with h0 | h1
  · let q : Int := k / 2
    have hk : k = 2 * q := by omega
    refine ⟨q * (2 * q + 1), ?_⟩
    rw [hk]; int_ring
  · let q : Int := k / 2
    have hk : k = 2 * q + 1 := by omega
    refine ⟨(2 * q + 1) * (q + 1), ?_⟩
    rw [hk]; int_ring

-- Theorem 9: For all u == 1 or 5 (mod 6), 72 | (u^6 - 1) (so 24 | v = (u^6 - 1)/3)
theorem odd_coprime3_v_div24 (k : Int) :
    ((6 * k + 1) ^ 6 - 1) % 72 = 0 ∧ ((6 * k + 5) ^ 6 - 1) % 72 = 0 := by
  rcases int_mul_succ_even k with ⟨m, hm⟩
  refine ⟨?_, ?_⟩
  · have h : (6 * k + 1) ^ 6 - 1 =
        72 * (648 * k ^ 6 + 648 * k ^ 5 + 270 * k ^ 4 + 60 * k ^ 3 + 7 * k ^ 2) +
        36 * (k * (k + 1)) := by int_ring
    rw [h, hm]
    have h72 : 72 * (648 * k ^ 6 + 648 * k ^ 5 + 270 * k ^ 4 + 60 * k ^ 3 + 7 * k ^ 2) +
        36 * (2 * m) =
        72 * (648 * k ^ 6 + 648 * k ^ 5 + 270 * k ^ 4 + 60 * k ^ 3 + 7 * k ^ 2 + m) := by int_ring
    rw [h72]
    exact Int.mul_emod_right 72 _
  · have h : (6 * k + 5) ^ 6 - 1 =
        72 * (648 * k ^ 6 + 3240 * k ^ 5 + 6750 * k ^ 4 + 7500 * k ^ 3 + 4687 * k ^ 2 + 1562 * k + 217) +
        36 * (k * (k + 1)) := by int_ring
    rw [h, hm]
    have h72 : 72 * (648 * k ^ 6 + 3240 * k ^ 5 + 6750 * k ^ 4 + 7500 * k ^ 3 + 4687 * k ^ 2 + 1562 * k + 217) +
        36 * (2 * m) =
        72 * (648 * k ^ 6 + 3240 * k ^ 5 + 6750 * k ^ 4 + 7500 * k ^ 3 + 4687 * k ^ 2 + 1562 * k + 217 + m) := by int_ring
    rw [h72]
    exact Int.mul_emod_right 72 _

-- Theorem 10: For all u == 2 or 4 (mod 6), 3 | (u^6 - 1) and (u^6 - 1)/3 is odd
theorem even_coprime3_v_odd (k : Int) :
    ((6 * k + 2) ^ 6 - 1) % 6 = 3 ∧ ((6 * k + 4) ^ 6 - 1) % 6 = 3 := by
  refine ⟨?_, ?_⟩
  · have h : (6 * k + 2) ^ 6 - 1 =
        6 * (7776 * k ^ 6 + 15552 * k ^ 5 + 12960 * k ^ 4 + 5760 * k ^ 3 + 1440 * k ^ 2 + 192 * k + 10) + 3 := by
      int_ring
    rw [h]; omega
  · have h : (6 * k + 4) ^ 6 - 1 =
        6 * (7776 * k ^ 6 + 31104 * k ^ 5 + 51840 * k ^ 4 + 46080 * k ^ 3 + 23040 * k ^ 2 + 6144 * k + 682) + 3 := by
      int_ring
    rw [h]; omega

-- Theorem 11: Exact 3-divisible lifting law for u = 3*k, z3 = 3*w
theorem div3_u_parity_lift (k w : Int) :
    ((3 * k) ^ 6 - 1) * (3 * w) ^ 2 = 3 * (3 * (729 * k ^ 6 - 1) * w ^ 2) := by
  int_ring

-- Theorem 12: Universal denominator-free rational parametrization for ALL u, m, n in Int
theorem rational_elliptic_parametrization_identity (u m n : Int) :
    deltaU u (3 * n * n + (u ^ 6 - 1) * m * m) (3 * n * n - (u ^ 6 - 1) * m * m) (6 * m * n) = 0 := by
  dsimp [deltaU]
  int_ring

-- ============================================================================
-- Section 4: Discriminants, M_2(Z) Scaling & Strict Monotonicity of R(u)
-- ============================================================================

-- Theorem 13: Exact discriminant formulas on the cone deltaU u z1 z2 z3 = 0
theorem discriminant_exact_formulas (u z1 z2 z3 : Int) (h : deltaU u z1 z2 z3 = 0) :
    3 * qDisc (formA u z1 z2 z3) = -(4 * u * u * (u ^ 6 - 4) * z3 * z3) ∧
    3 * qDisc (formB u z1 z2 z3) = 4 * (4 * u ^ 6 - 1) * z3 * z3 := by
  dsimp [deltaU] at h
  refine ⟨?_, ?_⟩
  · have hid : 3 * qDisc (formA u z1 z2 z3) + 4 * u * u * (u ^ 6 - 4) * z3 * z3 =
        -(4 * u * u * (3 * (z1 * z1 - z2 * z2) - (u * u * u * u * u * u - 1) * z3 * z3)) := by
      dsimp [qDisc, formA]; int_ring
    rw [h, Int.mul_zero, Int.neg_zero] at hid
    omega
  · have hid : 3 * qDisc (formB u z1 z2 z3) - 4 * (4 * u ^ 6 - 1) * z3 * z3 =
        4 * (3 * (z1 * z1 - z2 * z2) - (u * u * u * u * u * u - 1) * z3 * z3) := by
      dsimp [qDisc, formB]; int_ring
    rw [h, Int.mul_zero] at hid
    omega

-- Theorem 14: Universal M_2(Z) discriminant scaling disc(q^g) = (det g)^2 * disc(q)
theorem discriminant_m2z_scaling (q : QForm) (a b c d : Int) :
    qDisc (qAct q a b c d) = (a * d - b * c) ^ 2 * qDisc q := by
  cases q with | mk c0 c1 c2 =>
  dsimp [qDisc, qAct]
  int_ring

-- Theorem 15: Universal strict monotonicity of the absolute M_2(Z) invariant R(u) for all u >= 2
theorem m2z_ratio_strictly_decreasing (k : Nat) :
    let u := k + 2
    (4 * u ^ 6 - 1) * (u + 1) ^ 2 * ((u + 1) ^ 6 - 4) >
    (4 * (u + 1) ^ 6 - 1) * u ^ 2 * (u ^ 6 - 4) := by
  intro u
  have hu : u ≥ 2 := by omega
  have hu6 : u ^ 6 ≥ 64 := by
    have h2 : u * u ≥ 4 := Nat.mul_le_mul hu hu
    have h4 : (u * u) * (u * u) ≥ 16 := Nat.mul_le_mul h2 h2
    have h6 : ((u * u) * (u * u)) * (u * u) ≥ 64 := Nat.mul_le_mul h4 h2
    have heq : u ^ 6 = ((u * u) * (u * u)) * (u * u) := by
      simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.mul_assoc]
    omega
  have hu1_6 : (u + 1) ^ 6 > u ^ 6 := by
    have hlt : u + 1 > u := by omega
    have h2 : (u + 1) * (u + 1) > u * u := by
      have hm1 := Nat.mul_lt_mul_of_pos_right hlt (by omega : 0 < u + 1)
      have hm2 := Nat.mul_le_mul_left u (by omega : u ≤ u + 1)
      omega
    have h4 : ((u + 1) * (u + 1)) * ((u + 1) * (u + 1)) > (u * u) * (u * u) := by
      have hm1 := Nat.mul_lt_mul_of_pos_right h2 (by omega : 0 < (u + 1) * (u + 1))
      have hm2 := Nat.mul_le_mul_left (u * u) (Nat.le_of_lt h2)
      omega
    have h6 : (((u + 1) * (u + 1)) * ((u + 1) * (u + 1))) * ((u + 1) * (u + 1)) >
              ((u * u) * (u * u)) * (u * u) := by
      have hm1 := Nat.mul_lt_mul_of_pos_right h4 (by omega : 0 < (u + 1) * (u + 1))
      have hm2 := Nat.mul_le_mul_left ((u * u) * (u * u)) (Nat.le_of_lt h2)
      omega
    have heq1 : (u + 1) ^ 6 = (((u + 1) * (u + 1)) * ((u + 1) * (u + 1))) * ((u + 1) * (u + 1)) := by
      simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.mul_assoc]
    have heq0 : u ^ 6 = ((u * u) * (u * u)) * (u * u) := by
      simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.mul_assoc]
    omega
  -- Pure Nat proof: A = (4u^6 - 1)((u+1)^6 - 4) > (4(u+1)^6 - 1)(u^6 - 4) = B, and (u+1)^2 > u^2
  have hAB : (4 * u ^ 6 - 1) * ((u + 1) ^ 6 - 4) > (4 * (u + 1) ^ 6 - 1) * (u ^ 6 - 4) := by
    let a : Nat := u ^ 6
    let b : Nat := (u + 1) ^ 6
    change (4 * a - 1) * (b - 4) > (4 * b - 1) * (a - 4)
    have hL : (4 * a - 1) * (b - 4) + 16 * a + b = 4 * a * b + 4 := by
      have h1 : 4 * a ≥ 1 := by omega
      have h2 : b ≥ 4 := by omega
      have ha4 : 4 * a = (4 * a - 1) + 1 := by omega
      have hb4 : b = (b - 4) + 4 := by omega
      have hmul : 4 * a * b = ((4 * a - 1) + 1) * ((b - 4) + 4) := by rw [← ha4, ← hb4]
      simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul] at hmul
      omega
    have hR : (4 * b - 1) * (a - 4) + 16 * b + a = 4 * a * b + 4 := by
      have h1 : 4 * b ≥ 1 := by omega
      have h2 : a ≥ 4 := by omega
      have hb4 : 4 * b = (4 * b - 1) + 1 := by omega
      have ha4 : a = (a - 4) + 4 := by omega
      have hmul : 4 * b * a = ((4 * b - 1) + 1) * ((a - 4) + 4) := by rw [← hb4, ← ha4]
      simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul] at hmul
      have hcomm : 4 * b * a = 4 * a * b := by ac_rfl
      omega
    omega
  have hsq : (u + 1) ^ 2 > u ^ 2 := by
    have h1 : (u + 1) ^ 2 = (u + 1) * (u + 1) := by simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
    have h0 : u ^ 2 = u * u := by simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
    have hm1 := Nat.mul_lt_mul_of_pos_right (by omega : u < u + 1) (by omega : 0 < u + 1)
    have hm2 := Nat.mul_le_mul_left u (by omega : u ≤ u + 1)
    omega
  have hposB : (4 * (u + 1) ^ 6 - 1) * (u ^ 6 - 4) > 0 := by
    have h1 : 4 * (u + 1) ^ 6 - 1 > 0 := by omega
    have h2 : u ^ 6 - 4 > 0 := by omega
    exact Nat.mul_pos h1 h2
  have hposSq : (u + 1) ^ 2 > 0 := by omega
  have hs1 : (4 * u ^ 6 - 1) * ((u + 1) ^ 6 - 4) * (u + 1) ^ 2 >
             (4 * (u + 1) ^ 6 - 1) * (u ^ 6 - 4) * (u + 1) ^ 2 :=
    Nat.mul_lt_mul_of_pos_right hAB hposSq
  have hs2 : (4 * (u + 1) ^ 6 - 1) * (u ^ 6 - 4) * (u + 1) ^ 2 >
             (4 * (u + 1) ^ 6 - 1) * (u ^ 6 - 4) * u ^ 2 :=
    Nat.mul_lt_mul_of_pos_left hsq hposB
  have hcL : (4 * u ^ 6 - 1) * (u + 1) ^ 2 * ((u + 1) ^ 6 - 4) =
             (4 * u ^ 6 - 1) * ((u + 1) ^ 6 - 4) * (u + 1) ^ 2 := by ac_rfl
  have hcR : (4 * (u + 1) ^ 6 - 1) * u ^ 2 * (u ^ 6 - 4) =
             (4 * (u + 1) ^ 6 - 1) * (u ^ 6 - 4) * u ^ 2 := by ac_rfl
  omega

-- ============================================================================
-- Section 5: Remark 8 Obstructions, Example 7 & All-Mod-6 Primitive Witnesses
-- ============================================================================

-- Theorem 16: Remark 8 exact congruences for z3 = 4k + 1
theorem remark8_congruence_12_mod_16 (k : Int) :
    let z3 := 4 * k + 1
    ((z3 * z3 + 2 * z3 + 21) / 2) % 16 = 12 ∧
    ((z3 * z3 + 16 * z3 - 21) / 4) % 2 = 1 := by
  intro z3
  rcases int_mul_succ_even k with ⟨m, hm⟩
  refine ⟨?_, ?_⟩
  · have h : z3 * z3 + 2 * z3 + 21 = 2 * (8 * (k * (k + 1)) + 12) := by dsimp [z3]; int_ring
    have hdiv : (z3 * z3 + 2 * z3 + 21) / 2 = 8 * (k * (k + 1)) + 12 := by rw [h]; omega
    rw [hdiv, hm]
    omega
  · have h : z3 * z3 + 16 * z3 - 21 = 4 * (4 * k * k + 18 * k - 1) := by dsimp [z3]; int_ring
    have hdiv : (z3 * z3 + 16 * z3 - 21) / 4 = 4 * k * k + 18 * k - 1 := by rw [h]; omega
    rw [hdiv]
    have h2 : 4 * k * k + 18 * k - 1 = 2 * (2 * k * k + 9 * k - 1) + 1 := by int_ring
    rw [h2]
    omega

-- Theorem 17: Exhaustive mod-16 obstruction: 5*u^2 + v^2 != 12 (mod 16) for all u, v in Z/16Z
def checkNo12Inner (u : Nat) : Nat → Bool
  | 0 => true
  | v + 1 => (!Nat.beq ((5 * u * u + v * v) % 16) 12) && checkNo12Inner u v

def checkNo12Mod16 : Nat → Bool
  | 0 => true
  | u + 1 => checkNo12Inner u 16 && checkNo12Mod16 u

theorem mod16_obstruction_5u2_v2 :
    checkNo12Mod16 16 = true := by
  decide

-- Theorem 18: Exact M_2(Z) action of g = [[2,1],[-1,-2]] (det = -3) on BOTH Ramanujan forms
theorem ramanujan_row3_m2z_action :
    qAct ⟨6, 4, 4⟩ 2 1 (-1) (-2) = ⟨20, 20, 14⟩ ∧
    qAct ⟨5, 5, -3⟩ 2 1 (-1) (-2) = ⟨7, -17, -17⟩ := by
  decide

-- Theorem 19: Axiom-free certification of all 5 rows of Example 7 (u = 2)
def Example7RowProp (z1 z2 z3 a0 a1 a2 b0 b1 b2 : Int) : Prop :=
  z1 * z1 - z2 * z2 - 21 * z3 * z3 = 0 ∧
  z2 % 2 = 0 ∧
  a0 = z1 + z3 ∧ a1 = 2 * z2 ∧ a2 = z1 - z3 ∧
  2 * b0 = z2 + 8 * z3 ∧ b1 = z1 ∧ 2 * b2 = z2 - 8 * z3 ∧
  f4 ⟨a0, a1, a2⟩ = f4 ⟨b0, b1, b2⟩ ∧
  f5 ⟨a0, a1, a2⟩ = f5 ⟨b0, b1, b2⟩ ∧
  f6 ⟨a0, a1, a2⟩ = f6 ⟨b0, b1, b2⟩

theorem example7_all_five_rows_verified :
    Example7RowProp 5 2 1 6 4 4 5 5 (-3) ∧
    Example7RowProp 11 10 1 12 20 10 9 11 1 ∧
    Example7RowProp 17 10 3 20 20 14 17 17 (-7) ∧
    Example7RowProp 23 2 5 28 4 18 21 23 (-19) ∧
    Example7RowProp 38 10 8 46 20 30 37 38 (-27) := by
  unfold Example7RowProp
  decide

-- Theorem 20: Axiom-free certification of our 4 NEW primitive integral solutions
-- spanning ALL residue classes omitted by Theorem 1: u = 3, 5, 6, 7 (mod 6 = 3, 5, 0, 1)
def PrimitiveSolProp (u z1 z2 z3 a0 a1 a2 b0 b1 b2 : Int) : Prop :=
  deltaU u z1 z2 z3 = 0 ∧
  2 * a0 = u * (z1 + z3) ∧ a1 = u * z2 ∧ 2 * a2 = u * (z1 - z3) ∧
  2 * b0 = z2 + u * u * u * z3 ∧ b1 = z1 ∧ 2 * b2 = z2 - u * u * u * z3 ∧
  f4 ⟨a0, a1, a2⟩ = f4 ⟨b0, b1, b2⟩ ∧
  f5 ⟨a0, a1, a2⟩ = f5 ⟨b0, b1, b2⟩ ∧
  f6 ⟨a0, a1, a2⟩ = f6 ⟨b0, b1, b2⟩ ∧
  Nat.gcd (Nat.gcd (Nat.gcd a0.natAbs a1.natAbs) a2.natAbs)
          (Nat.gcd (Nat.gcd b0.natAbs b1.natAbs) b2.natAbs) = 1

theorem new_odd_and_div3_primitive_witnesses :
    PrimitiveSolProp 3 47 5 3 75 15 66 43 47 (-38) ∧
    PrimitiveSolProp 5 73 11 1 185 55 180 68 73 (-57) ∧
    PrimitiveSolProp 6 383 82 3 1158 492 1140 365 383 (-283) ∧
    PrimitiveSolProp 7 205 53 1 721 371 714 198 205 (-145) := by
  unfold PrimitiveSolProp
  decide

end FourQuadraticCubesSharp

#print axioms FourQuadraticCubesSharp.lemma2_general_expansion
#print axioms FourQuadraticCubesSharp.master_f5_identically_zero
#print axioms FourQuadraticCubesSharp.master_f4_f6_exact_factorization
#print axioms FourQuadraticCubesSharp.master_six_form_identity
#print axioms FourQuadraticCubesSharp.master_theorem_all_u
#print axioms FourQuadraticCubesSharp.lemma3_counterexample_family
#print axioms FourQuadraticCubesSharp.lemma3_denominator_exact_identity
#print axioms FourQuadraticCubesSharp.lemma3_zero_denom_characterization
#print axioms FourQuadraticCubesSharp.odd_coprime3_v_div24
#print axioms FourQuadraticCubesSharp.even_coprime3_v_odd
#print axioms FourQuadraticCubesSharp.div3_u_parity_lift
#print axioms FourQuadraticCubesSharp.rational_elliptic_parametrization_identity
#print axioms FourQuadraticCubesSharp.discriminant_exact_formulas
#print axioms FourQuadraticCubesSharp.discriminant_m2z_scaling
#print axioms FourQuadraticCubesSharp.m2z_ratio_strictly_decreasing
#print axioms FourQuadraticCubesSharp.remark8_congruence_12_mod_16
#print axioms FourQuadraticCubesSharp.mod16_obstruction_5u2_v2
#print axioms FourQuadraticCubesSharp.ramanujan_row3_m2z_action
#print axioms FourQuadraticCubesSharp.example7_all_five_rows_verified
#print axioms FourQuadraticCubesSharp.new_odd_and_div3_primitive_witnesses
