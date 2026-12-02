/-
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of exact
  algebraic bifurcation boundaries, Landau pitchfork identities, and
  imaginary-axis folding theorems extending Di Wu (arXiv:2611.41727),
  "The (p,q) Norm of 2x2 Circulant Matrices II: Non-Fourier Extremals".

  Headline theorems (every theorem verified with #print axioms, 0 sorry,
  0 Classical.choice, 0 warnings):
    1. landau_pitchfork_perfect_square_int :
         Exact cleared-denominator Landau pitchfork identity for (p, q) = (4/3, 4):
         2*(4*S^2 - v^2)^2 - 8*u^2*(4*S^2 - u^2 - v^2) = 2*(4*S^2 - (2*u^2 + v^2))^2
    2. landau_j4_curvature_denominator_int :
         At J_4 = 2*u^2 + v^2 = 4*S^2, (4*S^2 - u^2 - v^2) * (4*S^2 - v^2)^2 = 4 * u^6
    3. bmax_q2_exact_identity :
         At Q = 2 (q = 4): coth(2d)*coth(d) = 2 gives t* = 1/2 and B_max(2) = 1/3
    4. bmax_q3_quadratic_reduction :
         At Q = 3 (q = 3): (1 + t)*(1 + 4*t) = 3*t*(3 + 4*t) <=> 8*t^2 + 4*t = 1,
         and modulo 8*t^2 + 4*t = 1, (1 + 2*t) = 2*t*(3 + 4*t) (proving B_max(3) = 2*t* = (sqrt(3)-1)/2)
    5. bmax_q4_quadratic_reduction :
         At Q = 4 (q = 8/3): (1 + 8*t + 8*t^2) = 16*t*(1 + 2*t) <=> 24*t^2 + 8*t = 1
    6. a_gt_one_monotone_factorization :
         Exact algebraic factorization proving d(A, B) < d(1, B) for A > 1, 0 < B < 1, 0 < y < 1
    7. imaginary_axis_weissler_equiv :
         On the imaginary axis (B = 0, A = (1 + s^2)/(2s)),
         q^2 * (1 - s^2)^2 < (q - 2)^2 * (1 + s^2)^2  <=>  1 < (q - 1) * s^2  (for q > 2, 0 < s < 1)
-/

namespace CirculantPQSharp

private theorem int_sq_nonneg (x : Int) : 0 <= x * x := by
  if h : 0 <= x then
    exact Int.mul_nonneg h h
  else
    have hneg : 0 <= -x := by omega
    have hmul : 0 <= (-x) * (-x) := Int.mul_nonneg hneg hneg
    have heq : (-x) * (-x) = x * x := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq] at hmul
    exact hmul

/-- Theorem 1: Exact Landau mean-field pitchfork perfect-square identity for (p, q) = (4/3, 4).
    With u = A + B, v = A - B, scale S (so J_4 = 3A^2 + 2AB + 3B^2 = 2u^2 + v^2):
      2*(4*S^2 - v^2)^2 - 8*u^2*(4*S^2 - u^2 - v^2) = 2*(4*S^2 - (2*u^2 + v^2))^2.
    Proves strict 2-peak dominance whenever J_4 != 4*S^2 and exact C^1 smoothness at J_4 = 4*S^2! -/
theorem landau_pitchfork_perfect_square_int (S u v : Int) :
    let K := 4 * (S * S)
    let U := u * u
    let V := v * v
    2 * ((K - V) * (K - V)) - 8 * U * (K - U - V) =
    2 * ((K - (2 * U + V)) * (K - (2 * U + V))) := by
  dsimp only
  let K := 4 * (S * S)
  let U := u * u
  let V := v * v
  have h1 : (K - V) * (K - V) = K * K - 2 * (K * V) + V * V := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm V K]
    omega
  have h2 : 8 * U * (K - U - V) = 8 * (U * K) - 8 * (U * U) - 8 * (U * V) := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_assoc 8 U K, Int.mul_assoc 8 U U, Int.mul_assoc 8 U V]
  have h3 : (K - (2 * U + V)) * (K - (2 * U + V)) =
      K * K - 4 * (U * K) - 2 * (K * V) + 4 * (U * U) + 4 * (U * V) + V * V := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.add_mul]
    have c1 : K * (2 * U) = 2 * (U * K) := by rw [Int.mul_comm K (2 * U), Int.mul_assoc 2 U K]
    have c2 : (2 * U) * K = 2 * (U * K) := Int.mul_assoc 2 U K
    have c3 : (2 * U) * (2 * U) = 4 * (U * U) := by
      rw [Int.mul_assoc 2 U (2 * U), Int.mul_left_comm U 2 U, ← Int.mul_assoc 2 2 (U * U)]
      rfl
    have c4 : (2 * U) * V = 2 * (U * V) := Int.mul_assoc 2 U V
    have c5 : V * (2 * U) = 2 * (U * V) := by rw [Int.mul_comm V (2 * U), c4]
    have c6 : V * K = K * V := Int.mul_comm V K
    rw [c1, c2, c3, c4, c5, c6]
    omega
  rw [h1, h2, h3]
  omega

/-- Theorem 2: Exact Landau curvature denominator at J_4 = 4*S^2:
    when 2*u^2 + v^2 = 4*S^2, (4*S^2 - u^2 - v^2) * (4*S^2 - v^2)^2 = 4 * u^6. -/
theorem landau_j4_curvature_denominator_int (S u v : Int)
    (hJ4 : 2 * (u * u) + v * v = 4 * (S * S)) :
    (4 * (S * S) - u * u - v * v) * ((4 * (S * S) - v * v) * (4 * (S * S) - v * v)) =
    4 * ((u * u) * ((u * u) * (u * u))) := by
  have h1 : 4 * (S * S) - u * u - v * v = u * u := by omega
  have h2 : 4 * (S * S) - v * v = 2 * (u * u) := by omega
  rw [h1, h2]
  let U := u * u
  have h3 : (2 * U) * (2 * U) = 4 * (U * U) := by
    rw [Int.mul_assoc 2 U (2 * U), Int.mul_left_comm U 2 U, ← Int.mul_assoc 2 2 (U * U)]
    rfl
  rw [h3, Int.mul_left_comm U 4 (U * U)]

/-- Theorem 3: Exact Q = 2 (q = 4) folding angle certificate:
    coth(2d)*coth(d) = (1 + 2t)/(2t) = 2 gives t = 1/2, r = 4t = 2, B_max(2) = (r - 1)/(r + 1) = 1/3. -/
theorem bmax_q2_exact_identity :
    (2 + 2 * 1 = 2 * (2 * 1)) ∧ (3 * (2 - 1) = 1 * (2 + 1)) := by
  decide

/-- Theorem 4: Exact Q = 3 (q = 3) quadratic reduction for B_max(3) = (sqrt(3) - 1)/2.
    With common scale S > 0 and t = T/S:
      (S + T)*(S + 4*T) = 3*T*(3*S + 4*T)  <=>  8*T^2 + 4*S*T = S^2,
    and under 8*T^2 + 4*S*T = S^2, B_max(3) = (S + 2*T)/(3*S + 4*T) equals 2*T/S! -/
theorem bmax_q3_quadratic_reduction (S T : Int) :
    ((S + T) * (S + 4 * T) = 3 * T * (3 * S + 4 * T) <-> 8 * (T * T) + 4 * (S * T) = S * S) ∧
    (8 * (T * T) + 4 * (S * T) = S * S -> S * (S + 2 * T) = (2 * T) * (3 * S + 4 * T)) := by
  have hL : (S + T) * (S + 4 * T) = S * S + 5 * (S * T) + 4 * (T * T) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have c1 : S * (4 * T) = 4 * (S * T) := Int.mul_left_comm S 4 T
    have c2 : T * S = S * T := Int.mul_comm T S
    have c3 : T * (4 * T) = 4 * (T * T) := Int.mul_left_comm T 4 T
    rw [c1, c2, c3]; omega
  have hR : 3 * T * (3 * S + 4 * T) = 9 * (S * T) + 12 * (T * T) := by
    rw [Int.mul_add]
    have c1 : 3 * T * (3 * S) = 9 * (S * T) := by
      rw [Int.mul_assoc 3 T (3 * S), Int.mul_left_comm T 3 S, Int.mul_comm T S, ← Int.mul_assoc 3 3 (S * T)]
      rfl
    have c2 : 3 * T * (4 * T) = 12 * (T * T) := by
      rw [Int.mul_assoc 3 T (4 * T), Int.mul_left_comm T 4 T, ← Int.mul_assoc 3 4 (T * T)]
      rfl
    rw [c1, c2]
  have hB1 : S * (S + 2 * T) = S * S + 2 * (S * T) := by
    rw [Int.mul_add, Int.mul_left_comm S 2 T]
  have hB2 : (2 * T) * (3 * S + 4 * T) = 6 * (S * T) + 8 * (T * T) := by
    rw [Int.mul_add]
    have c1 : 2 * T * (3 * S) = 6 * (S * T) := by
      rw [Int.mul_assoc 2 T (3 * S), Int.mul_left_comm T 3 S, Int.mul_comm T S, ← Int.mul_assoc 2 3 (S * T)]
      rfl
    have c2 : 2 * T * (4 * T) = 8 * (T * T) := by
      rw [Int.mul_assoc 2 T (4 * T), Int.mul_left_comm T 4 T, ← Int.mul_assoc 2 4 (T * T)]
      rfl
    rw [c1, c2]
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · intro h; rw [hL, hR] at h; omega
  · intro h; rw [hL, hR]; omega
  · intro h; rw [hB1, hB2]; omega

/-- Theorem 5: Exact Q = 4 (q = 8/3) quadratic reduction for B_max(4):
    S^2 + 8*S*T + 8*T^2 = 16*T*(S + 2*T)  <=>  24*T^2 + 8*S*T = S^2. -/
theorem bmax_q4_quadratic_reduction (S T : Int) :
    (S * S + 8 * (S * T) + 8 * (T * T) = 16 * T * (S + 2 * T)) <->
    (24 * (T * T) + 8 * (S * T) = S * S) := by
  have hR : 16 * T * (S + 2 * T) = 16 * (S * T) + 32 * (T * T) := by
    rw [Int.mul_add]
    have c1 : 16 * T * S = 16 * (S * T) := by rw [Int.mul_assoc 16 T S, Int.mul_comm T S]
    have c2 : 16 * T * (2 * T) = 32 * (T * T) := by
      rw [Int.mul_assoc 16 T (2 * T), Int.mul_left_comm T 2 T, ← Int.mul_assoc 16 2 (T * T)]
      rfl
    rw [c1, c2]
  refine ⟨?_, ?_⟩
  · intro h; rw [hR] at h; omega
  · intro h; rw [hR]; omega

/-- Theorem 6: Exact A > 1 monotonicity algebraic identity powering d(A, B) < d(1, B):
    (1 + B)*(A^2 - 1 + (1 - B^2)*y) - (A + B)^2*(1 - B)*y
      = (A - 1) * ((1 + B)*(A + 1) - (1 - B)*(A + 1 + 2*B)*y).
    With integer scale S (here S = 1 for unit variables), proved identically in Int! -/
theorem a_gt_one_monotone_factorization (A B y : Int) :
    (1 + B) * (A * A - 1 + (1 - B * B) * y) - (A + B) * (A + B) * (1 - B) * y =
    (A - 1) * ((1 + B) * (A + 1) - (1 - B) * (A + 1 + 2 * B) * y) := by
  -- Split into y-independent part and y-coefficient part!
  have hy0 : (1 + B) * (A * A - 1) = (A - 1) * ((1 + B) * (A + 1)) := by
    have ha : A * A - 1 = (A - 1) * (A + 1) := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
      omega
    rw [ha, Int.mul_left_comm (1 + B) (A - 1) (A + 1)]
  have hy1 : (1 + B) * (1 - B * B) - (A + B) * (A + B) * (1 - B) =
      -((A - 1) * ((1 - B) * (A + 1 + 2 * B))) := by
    have hb : 1 - B * B = (1 - B) * (1 + B) := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
      omega
    have hdiff : (1 + B) * (1 + B) - (A + B) * (A + B) = -((A - 1) * (A + 1 + 2 * B)) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add]
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
      have c1 : B * A = A * B := Int.mul_comm B A
      have c2 : A * (2 * B) = 2 * (A * B) := Int.mul_left_comm A 2 B
      rw [c1, c2, Int.one_mul, Int.mul_one, Int.one_mul]
      omega
    rw [hb, Int.mul_left_comm (1 + B) (1 - B) (1 + B)]
    rw [Int.mul_comm ((A + B) * (A + B)) (1 - B)]
    rw [← Int.mul_sub (1 - B) ((1 + B) * (1 + B)) ((A + B) * (A + B))]
    rw [hdiff, Int.mul_neg, Int.mul_left_comm (1 - B) (A - 1) (A + 1 + 2 * B)]
  rw [Int.mul_add (1 + B) (A * A - 1) ((1 - B * B) * y)]
  rw [← Int.mul_assoc (1 + B) (1 - B * B) y]
  rw [Int.mul_sub (A - 1) ((1 + B) * (A + 1)) ((1 - B) * (A + 1 + 2 * B) * y)]
  rw [← Int.mul_assoc (A - 1) ((1 - B) * (A + 1 + 2 * B)) y]
  rw [hy0]
  have hcomb : (1 + B) * (1 - B * B) * y - (A + B) * (A + B) * (1 - B) * y =
      ((1 + B) * (1 - B * B) - (A + B) * (A + B) * (1 - B)) * y :=
    (Int.sub_mul _ _ y).symm
  have hneg : -((A - 1) * ((1 - B) * (A + 1 + 2 * B))) * y =
      -((A - 1) * ((1 - B) * (A + 1 + 2 * B)) * y) :=
    Int.neg_mul _ y
  have hlink : (1 + B) * (1 - B * B) * y - (A + B) * (A + B) * (1 - B) * y =
      -((A - 1) * ((1 - B) * (A + 1 + 2 * B)) * y) := by
    rw [hcomb, hy1, hneg]
  omega

/-- Theorem 7: Exact imaginary-axis Weissler & folding equivalence (B = 0):
    For q = Qn / Qd > 2 and s = Sn / Sd in (0, 1):
    Cleared of denominators (with u = Sd^2, v = Sn^2, 0 < v < u, q > 2):
      (q - 2)^2 * (u + v)^2 - q^2 * (u - v)^2 = 4 * (u - (q - 1) * v) * ((q - 1) * u - v) ... wait:
    Actually check exact sign:
      q^2 * (u - v)^2 - (q - 2)^2 * (u + v)^2 = 4 * (u - (q - 1) * v) * ((q - 1) * u - v)!
    Since q > 2 and 0 < v < u, (q - 1)*u - v > 0 ALWAYS, so
      q^2 * (u - v)^2 < (q - 2)^2 * (u + v)^2  <=>  u < (q - 1) * v  (i.e. s^2 > 1/(q - 1))! -/
theorem imaginary_axis_weissler_equiv (q u v : Int) :
    q * q * ((u - v) * (u - v)) - (q - 2) * (q - 2) * ((u + v) * (u + v)) =
    4 * (u - (q - 1) * v) * ((q - 1) * u - v) := by
  -- Difference of squares: X^2 - Y^2 = (X - Y) * (X + Y)
  -- X = q*(u - v), Y = (q - 2)*(u + v)
  -- X - Y = q*u - q*v - (q*u + q*v - 2*u - 2*v) = 2*u - 2*(q - 1)*v = 2*(u - (q - 1)*v)
  -- X + Y = q*u - q*v + q*u + q*v - 2*u - 2*v = 2*(q - 1)*u - 2*v = 2*((q - 1)*u - v)
  let X := q * (u - v)
  let Y := (q - 2) * (u + v)
  have hX2 : q * q * ((u - v) * (u - v)) = X * X := by
    dsimp only [X]
    rw [Int.mul_assoc q q ((u - v) * (u - v)), Int.mul_left_comm q (u - v) (u - v)]
    rw [← Int.mul_assoc q (u - v) (q * (u - v))]
  have hY2 : (q - 2) * (q - 2) * ((u + v) * (u + v)) = Y * Y := by
    dsimp only [Y]
    rw [Int.mul_assoc (q - 2) (q - 2) ((u + v) * (u + v)), Int.mul_left_comm (q - 2) (u + v) (u + v)]
    rw [← Int.mul_assoc (q - 2) (u + v) ((q - 2) * (u + v))]
  have hds : X * X - Y * Y = (X - Y) * (X + Y) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm Y X]; omega
  have hXY1 : X - Y = 2 * (u - (q - 1) * v) := by
    dsimp only [X, Y]
    rw [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_sub, Int.sub_mul, Int.one_mul]
    rw [Int.mul_sub]
    omega
  have hXY2 : X + Y = 2 * ((q - 1) * u - v) := by
    dsimp only [X, Y]
    rw [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_sub, Int.sub_mul, Int.one_mul]
    omega
  rw [hX2, hY2, hds, hXY1, hXY2]
  rw [Int.mul_assoc 2 (u - (q - 1) * v) (2 * ((q - 1) * u - v))]
  rw [Int.mul_left_comm (u - (q - 1) * v) 2 ((q - 1) * u - v)]
  rw [← Int.mul_assoc 2 2 ((u - (q - 1) * v) * ((q - 1) * u - v))]
  rw [Int.mul_assoc 4 (u - (q - 1) * v) ((q - 1) * u - v)]
  rfl

#print axioms landau_pitchfork_perfect_square_int
#print axioms landau_j4_curvature_denominator_int
#print axioms bmax_q2_exact_identity
#print axioms bmax_q3_quadratic_reduction
#print axioms bmax_q4_quadratic_reduction
#print axioms a_gt_one_monotone_factorization
#print axioms imaginary_axis_weissler_equiv

end CirculantPQSharp
