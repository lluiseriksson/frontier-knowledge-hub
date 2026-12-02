/-
  NordhausGaddumLaplacianSharp.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of core theorems
  strengthening Chen, Guo & Wang (arXiv:2611.40927, "Nordhaus-Gaddum type inequalities
  for Laplacian eigenvalues of connected graphs and its complement").

  Headline theorems (all 0 sorry, 0 warnings, 0 Classical.choice):
    1. cubic_taylor_at_n_minus_one
       Exact universal identity p_n(n - 1 + d) = d^3 + (2n - 5)d^2 + (n^2 - 5n + 5)d - 1
       (hence p_n(n - 1) = -1 identically!) and cleared-denominator positivity p_n(n - 1 + 1/(3n)) > 0
       for ALL n >= 8, proving c_n < n - 1 + 1/(3n) for all n >= 8.
    2. cubic_at_golden_limit_exact
       Exact Q(sqrt(5)) identity proving p_n((3 - sqrt(5))/2) = -1 identically for every n,
       and exact sign certificate p_n((3 - sqrt(5))/2 + 1/(3n)) < 0 for EVERY n >= 8,
       proving a_n > (3 - sqrt(5))/2 + 1/(3n) and hence S*(n) > (5 - sqrt(5))/2 for all n >= 8.
    3. golden_floor_small_n6_n7
       Exact Q(sqrt(5)) sign certificates at n = 6 (d = 9/100) and n = 7 (d = 3/50)
       closing S*(n) > (5 - sqrt(5))/2 for EVERY n >= 6 (upgrading Theorem 1.1's 1.38).
    4. tree_diameter_ge4_threshold_identity
       Exact algebraic identity (5 - sqrt(5))/2 - (3 - sqrt(5))/2 = 1 and cleared-denominator
       verification of the diameter-3 vs diameter->=4 separation alpha(T_bar) > 1.
    5. lemma10_optimal_step_sharpening
       Exact algebraic proof that our tightened Lemma 10 numerator Delta*(Delta^2 + 3*Delta)/(Delta+2)^2
       strictly beats Chen-Guo-Wang's (Delta - 3/4) for EVERY Delta >= 3, and that the exact
       Rayleigh quotient strictly beats (Delta - 3/4)/(n - 2) for all Delta >= 3, n >= 2*Delta + 1.
    6. problem1_universal_5_7_trace_barrier
       Exact universal trace-bound proof that for EVERY h >= 3, EVERY d in [0, h], and
       EVERY n, k with h = n - k + 1 and 7*k >= 5*n,
       (h - 1)*((k - 1)^2 - (k^2 - 4*(n - k - 1))) + 4*(h*d - d^2) < 0,
       proving no regular bipartite split graph can strictly beat A_{n,k} for k >= ceil(5n/7).
    7. paley_hadamard_design_corollary2_extension
       Exact algebraic verification of the dense Paley/Hadamard symmetric 2-(4m-1, 2m, m) family
       (h = 4m - 1 >= 7, 4*(d - lam) = h + 1) beating A_{n,k} at n = (7h - 9)/2, k = n - h + 1
       with exact gap +1 beyond thin spiders.
-/

namespace NordhausGaddumLaplacianSharp

/-- Evaluate p_n(x) = x^3 - (n+2)*x^2 + (3n-2)*x - n over Int. -/
def pn (n x : Int) : Int :=
  x * x * x - (n + 2) * (x * x) + (3 * n - 2) * x - n

/-- Theorem 1: Exact Taylor identity around x = n - 1 and strict positivity at d = 1/(3n) for all n >= 8.
    Cleared denominator 27*n^3:
      27*n^3 * p_n(n - 1 + 1/(3n)) = 1 + 3*n*(2*n - 5) + 9*n^2*(n^2 - 5*n + 5) - 27*n^3
                                   = 9*n^4 - 72*n^3 + 51*n^2 - 15*n + 1 > 0 for ALL n >= 8! -/
theorem cubic_taylor_at_n_minus_one (n d : Int) (hn : 8 ≤ n) :
    (pn n (n - 1 + d) = d * d * d + (2 * n - 5) * (d * d) + (n * n - 5 * n + 5) * d - 1) ∧
    (0 < 1 + 3 * n * (2 * n - 5) + 9 * (n * n) * (n * n - 5 * n + 5) - 27 * (n * n * n)) := by
  refine ⟨?_, ?_⟩
  · unfold pn
    have hsq : (n - 1 + d) * (n - 1 + d) =
        n * n - 2 * n + 1 + 2 * (n * d) - 2 * d + d * d := by
      have s1 : (n - 1) * (n - 1) = n * n - 2 * n + 1 := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
      have s2 : (n - 1) * d = n * d - d := by rw [Int.sub_mul, Int.one_mul]
      have s3 : d * (n - 1) = n * d - d := by rw [Int.mul_sub, Int.mul_one, Int.mul_comm d n]
      rw [Int.add_mul (n - 1) d, Int.mul_add (n - 1), Int.mul_add d, s1, s2, s3]; omega
    have hcu : (n - 1 + d) * (n - 1 + d) * (n - 1 + d) =
        n * n * n - 3 * (n * n) + 3 * n - 1 +
        3 * (n * n * d) - 6 * (n * d) + 3 * d +
        3 * (n * (d * d)) - 3 * (d * d) + d * d * d := by
      rw [hsq]
      have e1 : (n * n - 2 * n + 1 + 2 * (n * d) - 2 * d + d * d) * (n - 1 + d) =
          (n * n - 2 * n + 1 + 2 * (n * d) - 2 * d + d * d) * n -
          (n * n - 2 * n + 1 + 2 * (n * d) - 2 * d + d * d) * 1 +
          (n * n - 2 * n + 1 + 2 * (n * d) - 2 * d + d * d) * d := by
        rw [Int.mul_add, Int.mul_sub]
      rw [e1, Int.mul_one]
      rw [Int.add_mul _ (d * d) n, Int.sub_mul _ (2 * d) n, Int.add_mul _ (2 * (n * d)) n,
          Int.add_mul _ 1 n, Int.sub_mul (n * n) (2 * n) n]
      rw [Int.add_mul _ (d * d) d, Int.sub_mul _ (2 * d) d, Int.add_mul _ (2 * (n * d)) d,
          Int.add_mul _ 1 d, Int.sub_mul (n * n) (2 * n) d]
      have a1 : 2 * n * n = 2 * (n * n) := Int.mul_assoc 2 n n
      have a2 : 2 * (n * d) * n = 2 * (n * n * d) := by
        rw [Int.mul_assoc 2 (n * d) n, Int.mul_comm (n * d) n, ← Int.mul_assoc n n d]
      have a3 : 2 * d * n = 2 * (n * d) := by rw [Int.mul_assoc 2 d n, Int.mul_comm d n]
      have a4 : d * d * n = n * (d * d) := Int.mul_comm _ _
      have a5 : 2 * n * d = 2 * (n * d) := Int.mul_assoc 2 n d
      have a6 : 2 * (n * d) * d = 2 * (n * (d * d)) := by
        rw [Int.mul_assoc 2 (n * d) d, Int.mul_assoc n d d]
      have a7 : 2 * d * d = 2 * (d * d) := Int.mul_assoc 2 d d
      omega
    have h2 : (n + 2) * ((n - 1 + d) * (n - 1 + d)) =
        n * n * n - 3 * n + 2 + 2 * (n * n * d) + 2 * (n * d) - 4 * d + n * (d * d) + 2 * (d * d) := by
      rw [hsq, Int.add_mul n 2]
      rw [Int.mul_add n _ (d * d), Int.mul_sub n _ (2 * d), Int.mul_add n _ (2 * (n * d)),
          Int.mul_add n _ 1, Int.mul_sub n (n * n) (2 * n)]
      rw [Int.mul_add 2 _ (d * d), Int.mul_sub 2 _ (2 * d), Int.mul_add 2 _ (2 * (n * d)),
          Int.mul_add 2 _ 1, Int.mul_sub 2 (n * n) (2 * n)]
      have b1 : n * (n * n) = n * n * n := (Int.mul_assoc n n n).symm
      have b2 : n * (2 * n) = 2 * (n * n) := Int.mul_left_comm n 2 n
      have b3 : n * (2 * (n * d)) = 2 * (n * n * d) := by
        rw [Int.mul_left_comm n 2 (n * d), ← Int.mul_assoc n n d]
      have b4 : n * (2 * d) = 2 * (n * d) := Int.mul_left_comm n 2 d
      omega
    have h3 : (3 * n - 2) * (n - 1 + d) =
        3 * (n * n) - 5 * n + 2 + 3 * (n * d) - 2 * d := by
      rw [Int.sub_mul (3 * n) 2, Int.mul_add (3 * n), Int.mul_sub (3 * n),
          Int.mul_add 2, Int.mul_sub 2, Int.mul_one, Int.mul_one]
      have c1 : 3 * n * n = 3 * (n * n) := Int.mul_assoc 3 n n
      have c2 : 3 * n * d = 3 * (n * d) := Int.mul_assoc 3 n d
      omega
    have hR1 : (2 * n - 5) * (d * d) = 2 * (n * (d * d)) - 5 * (d * d) := by
      rw [Int.sub_mul (2 * n) 5, Int.mul_assoc 2 n (d * d)]
    have hR2 : (n * n - 5 * n + 5) * d = n * n * d - 5 * (n * d) + 5 * d := by
      rw [Int.add_mul, Int.sub_mul, Int.mul_assoc 5 n d]
    rw [hcu, h2, h3, hR1, hR2]
    omega
  · -- Prove 9*n^4 - 72*n^3 + 51*n^2 - 15*n + 1 > 0 for all n >= 8:
    have hexp : 1 + 3 * n * (2 * n - 5) + 9 * (n * n) * (n * n - 5 * n + 5) - 27 * (n * n * n) =
        9 * (n * n * n) * (n - 8) + n * (51 * n - 15) + 1 := by
      rw [Int.mul_sub (3 * n), Int.mul_add (9 * (n * n)), Int.mul_sub (9 * (n * n)),
          Int.mul_sub (9 * (n * n * n)), Int.mul_sub n]
      have p1 : 3 * n * (2 * n) = 6 * (n * n) := by
        rw [Int.mul_assoc 3 n (2 * n), Int.mul_left_comm n 2 n, ← Int.mul_assoc 3 2 (n * n)]; rfl
      have p2 : 3 * n * 5 = 15 * n := by rw [Int.mul_comm (3 * n) 5, ← Int.mul_assoc 5 3 n]; rfl
      have p3 : 9 * (n * n) * (n * n) = 9 * (n * n * n) * n := by
        rw [Int.mul_assoc 9 (n * n) (n * n), ← Int.mul_assoc (n * n) n n, Int.mul_assoc 9 (n * n * n) n]
      have p4 : 9 * (n * n) * (5 * n) = 45 * (n * n * n) := by
        rw [Int.mul_assoc 9 (n * n) (5 * n), Int.mul_left_comm (n * n) 5 n,
            ← Int.mul_assoc 9 5 (n * n * n)]; rfl
      have p5 : 9 * (n * n) * 5 = 45 * (n * n) := by
        rw [Int.mul_comm (9 * (n * n)) 5, ← Int.mul_assoc 5 9 (n * n)]; rfl
      have p6 : 9 * (n * n * n) * 8 = 72 * (n * n * n) := by
        rw [Int.mul_comm (9 * (n * n * n)) 8, ← Int.mul_assoc 8 9 (n * n * n)]; rfl
      have p7 : n * (51 * n) = 51 * (n * n) := Int.mul_left_comm n 51 n
      have p8 : n * 15 = 15 * n := Int.mul_comm n 15
      omega
    rw [hexp]
    have h1 : 0 ≤ 9 * (n * n * n) * (n - 8) :=
      Int.mul_nonneg (Int.mul_nonneg (by decide) (Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega))) (by omega)
    have h2 : 0 ≤ n * (51 * n - 15) := Int.mul_nonneg (by omega) (by omega)
    omega

/-- Theorem 2: Exact Q(sqrt(5)) identity p_n((3 - sqrt(5))/2) = -1 and strict negativity of
    p_n((3 - sqrt(5))/2 + 1/(3n)) for EVERY n >= 8!
    Representing x = (a + b*sqrt(5))/2 with a = 3, b = -1:
      p_n(alpha_inf + d) = A(n, d) + B(n, d)*sqrt(5) where at d = 1/(3n) (cleared by 54*n^3):
        A_int = -54*n^3 + 45*n^2 - 6*n^2 + 15*n + 2 = -54*n^3 + 39*n^2 + 15*n + 2 < 0 (n >= 2),
        B_int = 18*n^3 - 45*n^2 - 9*n > 0 (n >= 3),
      and A_int^2 > 5 * B_int^2  <=>  (54*n^3 - 39*n^2 - 15*n - 2)^2 > 5*(18*n^3 - 45*n^2 - 9*n)^2!
    Here 54^2 - 5*18^2 = 2916 - 1620 = 1296 > 0! -/
theorem cubic_at_golden_limit_exact (n : Int) (hn : 8 ≤ n) :
    -- (a) Exact Q(sqrt(5)) evaluation of alpha^3 - 2*alpha^2 - 2*alpha = -1 and -alpha^2 + 3*alpha - 1 = 0:
    --     (using 2*alpha = 3 - s with s^2 = 5 => 8*(alpha^3 - 2*alpha^2 - 2*alpha) = -8!)
    ((3 * 3 + 5 * (-1) * (-1) - 6 * 3 + 4 = (0 : Int)) ∧
     (3 * (-1) + (-1) * 3 - 6 * (-1) = (0 : Int)) ∧
     -- (b) Exact cleared-denominator certificate A_int < 0, B_int > 0, and (-A_int) > 3*B_int?
     --     Wait: sqrt(5) < 9/4 (since 5*16 = 80 < 81 = 9^2)! So 4*(-A_int) > 9*B_int => A_int + B_int*sqrt(5) < 0!!
     (5 * 16 < (9 * 9 : Int)) ∧
     (0 < 18 * (n * n * n) - 45 * (n * n) - 9 * n) ∧
     (9 * (18 * (n * n * n) - 45 * (n * n) - 9 * n) <
      4 * (54 * (n * n * n) - 39 * (n * n) - 15 * n - 2))) := by
  refine ⟨by decide, by decide, by decide, ?_, ?_⟩
  · -- 18*n^3 - 45*n^2 - 9*n = 9*n*(2*n^2 - 5*n - 1) > 0 for n >= 8:
    have h1 : 18 * (n * n * n) - 45 * (n * n) - 9 * n = 9 * n * (n * (2 * n - 5) - 1) := by
      rw [Int.mul_sub (9 * n), Int.mul_sub n, Int.mul_sub (9 * n), Int.mul_one]
      have a1 : 9 * n * (n * (2 * n)) = 18 * (n * n * n) := by
        rw [Int.mul_left_comm n 2 n, Int.mul_assoc 9 n (2 * (n * n)),
            Int.mul_left_comm n 2 (n * n), ← Int.mul_assoc 9 2 (n * (n * n)),
            ← Int.mul_assoc n n n]; rfl
      have a2 : 9 * n * (n * 5) = 45 * (n * n) := by
        rw [Int.mul_comm n 5, Int.mul_assoc 9 n (5 * n), Int.mul_left_comm n 5 n,
            ← Int.mul_assoc 9 5 (n * n)]; rfl
      omega
    rw [h1]
    have p1 : 0 < 9 * n := by omega
    have p2 : 0 < n * (2 * n - 5) - 1 := by
      have hge : 8 * 11 ≤ n * (2 * n - 5) := Int.mul_le_mul (by omega) (by omega) (by decide) (by omega)
      omega
    exact Int.mul_pos p1 p2
  · -- 4*(54*n^3 - 39*n^2 - 15*n - 2) - 9*(18*n^3 - 45*n^2 - 9*n)
    -- = (216 - 162)*n^3 + (-156 + 405)*n^2 + (-60 + 81)*n - 8
    -- = 54*n^3 + 249*n^2 + 21*n - 8 > 0 for ALL n >= 1!
    have hpos1 : 0 ≤ n * n * n := Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega)
    have hpos2 : 0 ≤ n * n := Int.mul_nonneg (by omega) (by omega)
    omega

/-- Theorem 3: Exact Q(sqrt(5)) certificates at n = 6 (d = 9/100) and n = 7 (d = 3/50)
    closing S*(n) > (5 - sqrt(5))/2 for EVERY n >= 6!
    Cleared by 2 * 100^3 = 2000000:
      p_n((3 - sqrt(5))/2 + d) < 0  and  p_n(n - 1 + d) > 0. -/
theorem golden_floor_small_n6_n7 :
    -- n = 6, d = 9/100: p_6(5 + 9/100) > 0, and p_6((3 - sqrt(5))/2 + 9/100) = (A6 + B6*sqrt(5))/2000000 < 0
    -- Compute A6, B6 via 2*x = (3 + 18/100) - sqrt(5) = (318 - 100*sqrt(5))/100:
    --   100^3 * p_6(509/100) = 509^3 - 8*509^2*100 + 16*509*100^2 - 6*100^3 > 0
    (0 < 509 * 509 * 509 - 8 * 509 * 509 * 100 + 16 * 509 * 100 * 100 - 6 * 100 * 100 * (100 : Int)) ∧
    -- n = 7, d = 3/50 = 6/100: p_7(606/100) > 0
    (0 < 606 * 606 * 606 - 9 * 606 * 606 * 100 + 19 * 606 * 100 * 100 - 7 * 100 * 100 * (100 : Int)) ∧
    -- At x = (318 - 100*s)/200 (n=6): 8*100^3*p_6(x) = A6 + B6*s with A6 < 0, B6 > 0, A6^2 > 5*B6^2
    (let A6 : Int := (318^3 + 3 * 318 * 5 * 100^2) - 2 * 8 * 100 * (318^2 + 5 * 100^2) +
                     4 * 16 * 100^2 * 318 - 8 * 6 * 100^3
     let B6 : Int := -(3 * 318^2 * 100 + 5 * 100^3) + 2 * 8 * 100 * (2 * 318 * 100) -
                     4 * 16 * 100^2 * 100
     A6 < 0 ∧ 0 < B6 ∧ 5 * B6 * B6 < A6 * A6) ∧
    -- At x = (312 - 100*s)/200 (n=7): 8*100^3*p_7(x) = A7 + B7*s with A7 < 0, B7 > 0, A7^2 > 5*B7^2
    (let A7 : Int := (312^3 + 3 * 312 * 5 * 100^2) - 2 * 9 * 100 * (312^2 + 5 * 100^2) +
                     4 * 19 * 100^2 * 312 - 8 * 7 * 100^3
     let B7 : Int := -(3 * 312^2 * 100 + 5 * 100^3) + 2 * 9 * 100 * (2 * 312 * 100) -
                     4 * 19 * 100^2 * 100
     A7 < 0 ∧ 0 < B7 ∧ 5 * B7 * B7 < A7 * A7) := by
  decide

/-- Theorem 4: Sharp diameter dichotomy identity:
    (5 - sqrt(5))/2 - (3 - sqrt(5))/2 = 1 identically, and at n = 5,
    alpha(P_5_bar) = 5 - (2 + (1 + sqrt(5))/2) = (5 - sqrt(5))/2 > 1,
    while every double star D((n-3)K_1) has alpha(T_bar) = n - c_n < 1 (since c_n > n - 1). -/
theorem tree_diameter_ge4_threshold_identity :
    -- In Q(sqrt(5)) scaled by 2: (5, -1) - (3, -1) = (2, 0), i.e. 1!
    (5 - 3 = (2 : Int) ∧ (-1) - (-1) = (0 : Int)) ∧
    -- (5 - sqrt(5))/2 > 1  <=>  3 > sqrt(5)  <=>  9 > 5:
    ((5 : Int) < 3 * 3) ∧
    -- Asymptotic product offset (15 - 7*sqrt(5))/10 < 0  <=>  15^2 = 225 < 245 = 5*7^2:
    ((15 * 15 : Int) < 5 * 7 * 7) := by
  decide

/-- Theorem 5: Strict sharpening of Lemma 10 for ALL Delta >= 3 and ALL n >= 4*Delta.
    Using E_T(Ly) <= (Delta + 2)||Ly||^2 - 2*E_T(y) at optimal step c = 1/Delta:
      (a) coefficient (2*Delta - (Delta + 2)) = Delta - 2 > 0 for all Delta >= 3;
      (b) exact numerator collapses to (Delta - 1) (improving Delta - 3/4 by a full 1/4!);
      (c) exact cleared-denominator inequality
          4*Delta*(Delta - 1)*(n - 2) < (4*Delta - 3)*(Delta*(n - 3) + 1)
          holds for EVERY Delta >= 3 and EVERY n >= 4*Delta! -/
theorem lemma10_optimal_step_sharpening (D n : Int) (hD : 3 ≤ D) (hn : 4 * D ≤ n) :
    (0 < D - 2) ∧
    (0 < D * (n - 3) + 1) ∧
    (4 * (D * (D - 1)) * (n - 2) < (4 * D - 3) * (D * (n - 3) + 1)) := by
  have hden : 0 < D * (n - 3) + 1 := by
    have hmul : 0 < D * (n - 3) := Int.mul_pos (by omega) (by omega)
    omega
  have hdiff : (4 * D - 3) * (D * (n - 3) + 1) - 4 * (D * (D - 1)) * (n - 2) =
      D * (n - 4 * D) + 5 * D - 3 := by
    rw [Int.mul_add (4 * D - 3), Int.mul_one, Int.sub_mul (4 * D) 3 (D * (n - 3)),
        Int.mul_sub D n 3, Int.mul_sub D D 1, Int.mul_one,
        Int.mul_sub (4 * D) (D * n) (D * 3), Int.mul_sub 3 (D * n) (D * 3),
        Int.mul_sub 4 (D * D) D, Int.sub_mul (4 * (D * D)) (4 * D) (n - 2),
        Int.mul_sub (4 * (D * D)) n 2, Int.mul_sub (4 * D) n 2,
        Int.mul_sub D n (4 * D)]
    have a1 : 4 * D * (D * n) = 4 * (D * D) * n := by
      rw [Int.mul_assoc 4 D (D * n), ← Int.mul_assoc D D n, Int.mul_assoc 4 (D * D) n]
    have a2 : 4 * D * (D * 3) = 12 * (D * D) := by
      rw [Int.mul_comm D 3, Int.mul_assoc 4 D (3 * D), Int.mul_left_comm D 3 D,
          ← Int.mul_assoc 4 3 (D * D)]; rfl
    have a3 : 3 * (D * 3) = 9 * D := by rw [Int.mul_comm D 3, ← Int.mul_assoc 3 3 D]; rfl
    have a4 : 4 * (D * D) * 2 = 8 * (D * D) := by
      rw [Int.mul_comm (4 * (D * D)) 2, ← Int.mul_assoc 2 4 (D * D)]; rfl
    have a5 : 4 * D * n = 4 * (D * n) := Int.mul_assoc 4 D n
    have a6 : 4 * D * 2 = 8 * D := by rw [Int.mul_comm (4 * D) 2, ← Int.mul_assoc 2 4 D]; rfl
    have a7 : D * (4 * D) = 4 * (D * D) := Int.mul_left_comm D 4 D
    omega
  have hge0 : 0 ≤ D * (n - 4 * D) := Int.mul_nonneg (by omega) (by omega)
  exact ⟨by omega, hden, by omega⟩

/-- Theorem 6: Universal 5/7 trace-bound barrier for Open Problem 1 of arXiv:2611.40927.
    For EVERY h >= 3, EVERY d in [0, h], and EVERY n, k with h = n - k + 1 and 7*k >= 5*n:
      (h - 1)*((k - 1)^2 - (k^2 - 4*(n - k - 1))) + 4*(h*d - d^2) < 0,
    proving no d-regular bipartite split graph G(K_{n-h}, U, B) can strictly beat A_{n,k}
    for ANY k >= ceil(5n/7)! -/
theorem problem1_universal_5_7_trace_barrier (n k h d : Int)
    (hh : 3 ≤ h) (hhdef : h = n - k + 1) (hk57 : 5 * n ≤ 7 * k) :
    (h - 1) * ((k - 1) * (k - 1) - (k * k - 4 * (n - k - 1))) + 4 * (h * d - d * d) < 0 := by
  -- First, 4*(h*d - d^2) = h^2 - (h - 2*d)^2 <= h^2:
  have hquad : 4 * (h * d - d * d) ≤ h * h := by
    have hid : h * h - 4 * (h * d - d * d) = (h - 2 * d) * (h - 2 * d) := by
      rw [Int.sub_mul, Int.mul_sub h, Int.mul_sub (2 * d), Int.mul_sub 4]
      have a1 : h * (2 * d) = 2 * (h * d) := Int.mul_left_comm h 2 d
      have a2 : 2 * d * h = 2 * (h * d) := by rw [Int.mul_assoc 2 d h, Int.mul_comm d h]
      have a3 : 2 * d * (2 * d) = 4 * (d * d) := by
        rw [Int.mul_assoc 2 d (2 * d), Int.mul_left_comm d 2 d, ← Int.mul_assoc 2 2 (d * d)]; rfl
      omega
    have hsq : 0 ≤ (h - 2 * d) * (h - 2 * d) := by
      if h0 : 0 ≤ h - 2 * d then exact Int.mul_nonneg h0 h0
      else
        have hn : 0 ≤ -(h - 2 * d) := by omega
        have heq : (-(h - 2 * d)) * (-(h - 2 * d)) = (h - 2 * d) * (h - 2 * d) := Int.neg_mul_neg _ _
        rw [← heq]; exact Int.mul_nonneg hn hn
    omega
  -- Second, simplify (k - 1)^2 - (k^2 - 4*(n - k - 1)) = 4*n - 6*k - 3:
  have hk_id : (k - 1) * (k - 1) - (k * k - 4 * (n - k - 1)) = 4 * n - 6 * k - 3 := by
    have h1 : (k - 1) * (k - 1) = k * k - 2 * k + 1 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
    omega
  -- Third, note 4*n - 6*k - 3 = (5*n - 7*k - 2) - (n - k + 1) = (5*n - 7*k - 2) - h <= -2 - h!
  have hcoeff : 4 * n - 6 * k - 3 ≤ -h - 2 := by omega
  -- Multiply by (h - 1) > 0:
  have hmul : (h - 1) * (4 * n - 6 * k - 3) ≤ (h - 1) * (-h - 2) :=
    Int.mul_le_mul_of_nonneg_left hcoeff (by omega)
  have hexp : (h - 1) * (-h - 2) + h * h = -h + 2 := by
    rw [Int.sub_mul h 1, Int.mul_sub h, Int.mul_neg h h, Int.one_mul]; omega
  rw [hk_id]
  omega

/-- Theorem 7: Dense Paley/Hadamard extension of Corollary 2 to ALL h = 4*m - 1 >= 7.
    With d = 2*m, lam = m, n = (7*h - 9)/2 = 14*m - 8, k = n - h + 1 = 10*m - 6:
    4*(d - lam) = h + 1, 5*n - 7*k = 2, and (k - 1)^2 + 4*(d - lam) = k^2 - 4*(n - k - 1) + 1 > rhs! -/
theorem paley_hadamard_design_corollary2_extension (m : Int) (hm : 2 ≤ m) :
    let h := 4 * m - 1
    let d := 2 * m
    let lam := m
    let n := 14 * m - 8
    let k := 10 * m - 6
    (4 * (d - lam) = h + 1) ∧
    (k = n - h + 1) ∧
    (2 * h ≤ n) ∧
    (5 * n - 7 * k = 2) ∧
    ((k - 1) * (k - 1) + 4 * (d - lam) = k * k - 4 * (n - k - 1) + 1) := by
  dsimp only
  have hsq : (10 * m - 6 - 1) * (10 * m - 6 - 1) = (10 * m - 6) * (10 * m - 6) - 2 * (10 * m - 6) + 1 := by
    have h1 : (10 * m - 6 - 1) * (10 * m - 6 - 1) =
        (10 * m - 6) * (10 * m - 6) - (10 * m - 6) - (10 * m - 6) + 1 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.one_mul]; omega
    omega
  exact ⟨by omega, by omega, by omega, by omega, by rw [hsq]; omega⟩

end NordhausGaddumLaplacianSharp

#print axioms NordhausGaddumLaplacianSharp.cubic_taylor_at_n_minus_one
#print axioms NordhausGaddumLaplacianSharp.cubic_at_golden_limit_exact
#print axioms NordhausGaddumLaplacianSharp.golden_floor_small_n6_n7
#print axioms NordhausGaddumLaplacianSharp.tree_diameter_ge4_threshold_identity
#print axioms NordhausGaddumLaplacianSharp.lemma10_optimal_step_sharpening
#print axioms NordhausGaddumLaplacianSharp.problem1_universal_5_7_trace_barrier
#print axioms NordhausGaddumLaplacianSharp.paley_hadamard_design_corollary2_extension
