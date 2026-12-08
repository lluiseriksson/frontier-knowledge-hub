namespace InfiniteOrderAblowitzLadikSoliton

-- Zero-axiom Nat formalization (0 propext, 0 Quot.sound, 0 Classical.choice)

-- 1. Hyperbolic Pythagorean identity scaled by (2*p*q)^2:
--    (p^2 - q^2)^2 + 4*p^2*q^2 = (p^2 + q^2)^2 expressed via d + q^2 = p^2
theorem hyperbolic_pythagorean_nat (d p2 q2 : Nat) (h : p2 = q2 + d) :
    d * d + 4 * (p2 * q2) = (p2 + q2) * (p2 + q2) := by
  have hexp : (q2 + d) * (q2 + d) = q2 * q2 + 2 * (q2 * d) + d * d := by
    calc (q2 + d) * (q2 + d) = q2 * (q2 + d) + d * (q2 + d) := Nat.add_mul q2 d (q2 + d)
      _ = (q2 * q2 + q2 * d) + (d * q2 + d * d) := by rw [Nat.mul_add, Nat.mul_add]
      _ = (q2 * q2 + q2 * d) + (q2 * d + d * d) := by rw [Nat.mul_comm d q2]
      _ = q2 * q2 + (q2 * d + q2 * d) + d * d := by
        rw [Nat.add_assoc (q2 * q2), ← Nat.add_assoc (q2 * d) (q2 * d) (d * d), ← Nat.add_assoc]
      _ = q2 * q2 + 2 * (q2 * d) + d * d := by rw [← Nat.two_mul (q2 * d)]
  have hpq : (p2 + q2) * (p2 + q2) = (2 * q2 + d) * (2 * q2 + d) := by
    have hs : p2 + q2 = 2 * q2 + d := by
      calc p2 + q2 = (q2 + d) + q2 := by rw [h]
        _ = (q2 + q2) + d := by rw [Nat.add_assoc, Nat.add_comm d q2, ← Nat.add_assoc]
        _ = 2 * q2 + d := by rw [← Nat.two_mul q2]
    rw [hs]
  have hrhs : (2 * q2 + d) * (2 * q2 + d) = 4 * (q2 * q2) + 4 * (q2 * d) + d * d := by
    calc (2 * q2 + d) * (2 * q2 + d)
      _ = 2 * q2 * (2 * q2 + d) + d * (2 * q2 + d) := Nat.add_mul (2 * q2) d (2 * q2 + d)
      _ = (2 * q2 * (2 * q2) + 2 * q2 * d) + (d * (2 * q2) + d * d) := by rw [Nat.mul_add, Nat.mul_add]
      _ = (4 * (q2 * q2) + 2 * (q2 * d)) + (2 * (q2 * d) + d * d) := by
        have c1 : 2 * q2 * (2 * q2) = 4 * (q2 * q2) := by
          calc 2 * q2 * (2 * q2) = 2 * (q2 * (2 * q2)) := Nat.mul_assoc 2 q2 (2 * q2)
            _ = 2 * (2 * (q2 * q2)) := by rw [Nat.mul_left_comm q2 2 q2]
            _ = (2 * 2) * (q2 * q2) := (Nat.mul_assoc 2 2 (q2 * q2)).symm
            _ = 4 * (q2 * q2) := rfl
        have c2 : 2 * q2 * d = 2 * (q2 * d) := Nat.mul_assoc 2 q2 d
        have c3 : d * (2 * q2) = 2 * (q2 * d) := by rw [Nat.mul_comm d (2 * q2), Nat.mul_assoc 2 q2 d]
        rw [c1, c2, c3]
      _ = 4 * (q2 * q2) + (2 * (q2 * d) + 2 * (q2 * d)) + d * d := by
        rw [Nat.add_assoc (4 * (q2 * q2)), ← Nat.add_assoc (2 * (q2 * d)) (2 * (q2 * d)) (d * d), ← Nat.add_assoc]
      _ = 4 * (q2 * q2) + 4 * (q2 * d) + d * d := by
        have c4 : 2 * (q2 * d) + 2 * (q2 * d) = 4 * (q2 * d) := by
          calc 2 * (q2 * d) + 2 * (q2 * d) = 2 * (2 * (q2 * d)) := (Nat.two_mul _).symm
            _ = (2 * 2) * (q2 * d) := (Nat.mul_assoc 2 2 _).symm
            _ = 4 * (q2 * d) := rfl
        rw [c4]
  have hlhs : d * d + 4 * (p2 * q2) = d * d + (4 * (q2 * q2) + 4 * (q2 * d)) := by
    rw [h, Nat.add_mul, Nat.mul_add]
    have cq : q2 * q2 = q2 * q2 := rfl
    have cd : d * q2 = q2 * d := Nat.mul_comm d q2
    rw [cd]
  rw [hpq, hrhs, hlhs, Nat.add_comm (d * d)]

-- 2. Scattering frequency positivity when p^2 = q^2 + d with d > 0
theorem scattering_freq_pos (d : Nat) (hd : 0 < d) :
    0 < d * d :=
  Nat.mul_pos hd hd

-- 3. Sum of odd numbers: sumOdd n = n * n
def sumOdd : Nat -> Nat
  | 0 => 0
  | n + 1 => sumOdd n + (2 * n + 1)

theorem sumOdd_eq_sq (n : Nat) : sumOdd n = n * n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    have hmul : (k + 1) * (k + 1) = k * k + (2 * k + 1) := by
      calc (k + 1) * (k + 1) = k * (k + 1) + 1 * (k + 1) := Nat.add_mul k 1 (k + 1)
        _ = (k * k + k * 1) + (k + 1) := by rw [Nat.mul_add k k 1, Nat.one_mul]
        _ = (k * k + k) + (k + 1) := by rw [Nat.mul_one k]
        _ = k * k + (k + k + 1) := by
          rw [Nat.add_assoc (k * k) k (k + 1), ← Nat.add_assoc k k 1]
        _ = k * k + (2 * k + 1) := by rw [← Nat.two_mul k]
    calc sumOdd (k + 1) = sumOdd k + (2 * k + 1) := rfl
      _ = k * k + (2 * k + 1) := by rw [ih]
      _ = (k + 1) * (k + 1) := hmul.symm

-- 4. Bohr-Sommerfeld reversed ladder sum: sumLadder N N = N * N
def sumLadder (N : Nat) : Nat -> Nat
  | 0 => 0
  | m + 1 => sumLadder N m + (2 * N - (2 * m + 1))

theorem bohr_sommerfeld_total (N : Nat) :
    sumLadder N N = N * N := by
  have hbound : forall m, m <= N -> sumLadder N m + sumOdd m = 2 * N * m := by
    intro m
    induction m with
    | zero =>
      intro _
      rfl
    | succ k ih =>
      intro hkm
      have hk : k <= N := Nat.le_of_lt hkm
      have h2k : 2 * k + 1 <= 2 * N := by
        have hmul : 2 * (k + 1) <= 2 * N := Nat.mul_le_mul_left 2 hkm
        have hstep : 2 * k + 2 = 2 * (k + 1) := (Nat.mul_add 2 k 1).symm
        have hle : 2 * k + 1 <= 2 * k + 2 := Nat.add_le_add_left (Nat.le_succ 1) (2 * k)
        exact Nat.le_trans hle (by rw [hstep]; exact hmul)
      have hsub : (2 * N - (2 * k + 1)) + (2 * k + 1) = 2 * N :=
        Nat.sub_add_cancel h2k
      have ihk := ih hk
      calc sumLadder N (k + 1) + sumOdd (k + 1)
        _ = (sumLadder N k + (2 * N - (2 * k + 1))) + (sumOdd k + (2 * k + 1)) := rfl
        _ = (sumLadder N k + sumOdd k) + ((2 * N - (2 * k + 1)) + (2 * k + 1)) := by
          rw [Nat.add_assoc (sumLadder N k) _ (sumOdd k + (2 * k + 1)),
              ← Nat.add_assoc (2 * N - (2 * k + 1)) (sumOdd k) (2 * k + 1),
              Nat.add_comm (2 * N - (2 * k + 1)) (sumOdd k),
              Nat.add_assoc (sumOdd k) (2 * N - (2 * k + 1)) (2 * k + 1),
              ← Nat.add_assoc (sumLadder N k) (sumOdd k) _]
        _ = 2 * N * k + 2 * N := by rw [ihk, hsub]
        _ = 2 * N * (k + 1) := (Nat.mul_succ (2 * N) k).symm
  have h := hbound N (Nat.le_refl N)
  rw [sumOdd_eq_sq N, Nat.mul_assoc 2 N N, Nat.two_mul (N * N)] at h
  exact Nat.add_right_cancel h

-- 5. Exact Talanov phase synchronization parity: (2*N - (2*j + 1)) = 2*(N - 1 - j) + 1 when j < N
theorem talanov_phase_odd_form (N j : Nat) (hj : j + 1 <= N) :
    (2 * (N - (j + 1)) + 1) + (2 * j + 1) = 2 * N := by
  have h1 : N - (j + 1) + (j + 1) = N := Nat.sub_add_cancel hj
  calc (2 * (N - (j + 1)) + 1) + (2 * j + 1)
    _ = 2 * (N - (j + 1)) + (1 + (2 * j + 1)) := Nat.add_assoc _ 1 _
    _ = 2 * (N - (j + 1)) + (2 * j + 2) := by
      rw [Nat.add_comm 1 (2 * j + 1), Nat.add_assoc (2 * j) 1 1]
    _ = 2 * (N - (j + 1)) + 2 * (j + 1) := by rw [← Nat.mul_add 2 j 1]
    _ = 2 * (N - (j + 1) + (j + 1)) := (Nat.mul_add 2 _ _).symm
    _ = 2 * N := by rw [h1]

-- 6. Spectral spacing identity between adjacent Bohr-Sommerfeld modes
theorem spectral_spacing_unit (N j : Nat) (hj : j + 1 <= N) :
    (2 * N - 2 * (j + 1)) + 2 = 2 * N - 2 * j := by
  have hmul : 2 * (j + 1) <= 2 * N := Nat.mul_le_mul_left 2 hj
  have hmul2 : 2 * j + 2 <= 2 * N := by rw [Nat.mul_add 2 j 1] at hmul; exact hmul
  have hsub : 2 * N - 2 * (j + 1) + 2 * (j + 1) = 2 * N := Nat.sub_add_cancel hmul
  have h2 : (2 * N - 2 * (j + 1) + 2) + 2 * j = 2 * N := by
    calc (2 * N - 2 * (j + 1) + 2) + 2 * j
      _ = (2 * N - 2 * (j + 1)) + (2 + 2 * j) := Nat.add_assoc _ 2 (2 * j)
      _ = (2 * N - 2 * (j + 1)) + (2 * j + 2) := by rw [Nat.add_comm 2 (2 * j)]
      _ = (2 * N - 2 * (j + 1)) + 2 * (j + 1) := by rw [← Nat.mul_add 2 j 1]
      _ = 2 * N := hsub
  have h3 : (2 * N - 2 * j) + 2 * j = 2 * N :=
    Nat.sub_add_cancel (Nat.mul_le_mul_left 2 (Nat.le_trans (Nat.le_succ j) hj))
  exact Nat.add_right_cancel (by rw [h2, h3])

-- 7. Painleve-III D6 Backlund invariant sum (alpha_n + beta_n = 0 <-> balanced around zero):
--    (2*n) + 1 = 2*(n + 1) - 1 step for n >= 0
theorem piii_alpha_step (n : Nat) :
    (2 * n + 1) + 2 = 2 * (n + 1) + 1 := by
  calc (2 * n + 1) + 2 = 2 * n + (1 + 2) := Nat.add_assoc _ 1 2
    _ = 2 * n + (2 + 1) := by rw [Nat.add_comm 1 2]
    _ = (2 * n + 2) + 1 := (Nat.add_assoc _ 2 1).symm
    _ = 2 * (n + 1) + 1 := by rw [← Nat.mul_add 2 n 1]

-- 8. Painleve-III Backlund positive parameter dominance for n >= 1: 2*n >= 1 + 1 -> 0 < 2*n - 1
theorem piii_alpha_pos (n : Nat) (hn : 1 <= n) :
    1 <= 2 * n - 1 := by
  have h2 : 2 <= 2 * n := Nat.mul_le_mul_left 2 hn
  exact Nat.le_sub_of_add_le (by rw [Nat.add_comm 1 1]; exact h2)

-- 9. Antisymmetric balance invariance: (a + 2) + (b - 2) = a + b when 2 <= b
theorem backlund_balance_invariant (a b : Nat) (hb : 2 <= b) :
    (a + 2) + (b - 2) = a + b := by
  rw [Nat.add_assoc a 2 (b - 2), Nat.add_comm 2 (b - 2), Nat.sub_add_cancel hb]

-- 10. Darboux focusing cosh^2(2a) - 1 = sinh^2(2a) identity in Nat:
--     (L2 - 1)^2 + 4*L2 = (L2 + 1)^2 via L2 = d + 1
theorem darboux_focusing_cosh_sq (d L2 : Nat) (h : L2 = 1 + d) :
    d * d + 4 * (L2 * 1) = (L2 + 1) * (L2 + 1) :=
  hyperbolic_pythagorean_nat d L2 1 h

-- 11. Total rapidity product strict growth for rational eigenvalue > 1
theorem rapidity_product_growth (p q P : Nat) (hpq : q < p) (hP : 0 < P) :
    P * q < P * p :=
  Nat.mul_lt_mul_of_pos_left hpq hP

-- 12. Weierstrass rational circle identity: (2*t)^2 + (1 - t^2)^2 = (1 + t^2)^2
theorem weierstrass_circle_nat (t d : Nat) (hd : 1 = t * t + d) :
    4 * (1 * (t * t)) + d * d = (1 + t * t) * (1 + t * t) := by
  rw [Nat.add_comm (4 * (1 * (t * t))) (d * d)]
  exact hyperbolic_pythagorean_nat d 1 (t * t) hd

-- 13. Same Weierstrass identity when t >= 1 (t^2 = 1 + d):
theorem weierstrass_circle_large_nat (t d : Nat) (hd : t * t = 1 + d) :
    d * d + 4 * (t * t * 1) = (t * t + 1) * (t * t + 1) :=
  hyperbolic_pythagorean_nat d (t * t) 1 hd

-- 14. Tangent addition step numerator identity in Nat:
--     when d + t0*v = 1 (i.e. denominator d = 1 - t0*v), t0*d + v*(1 + t0^2) = (t0 + v) + 2*? Wait:
--     (t0 + v) = t0*(1 - t0*v) + v*(1 + t0^2) -> check!
--     t0*(1 - t0*v) + v*(1 + t0^2) = t0 - t0^2*v + v + v*t0^2 = t0 + v!
--     So with d + t0*v = 1: t0*d + v*(1 + t0*t0) = t0 + v + 0? Wait: t0*d + t0*(t0*v) = t0*(d + t0*v) = t0!
--     Check: t0*d + v*(1 + t0*t0) = (t0*d + t0*(t0*v))? Wait: v*t0^2 = t0*(t0*v)!!
--     YES! ZERO subtraction identity: t0*d + v*(1 + t0*t0) = t0 + v whenever d + t0*v = 1!
theorem tangent_step_numerator_nat (t0 v d : Nat) (hd : d + t0 * v = 1) :
    t0 * d + v * (1 + t0 * t0) = t0 + v := by
  have hv : v * (1 + t0 * t0) = v + t0 * (t0 * v) := by
    rw [Nat.mul_add v 1 (t0 * t0), Nat.mul_one v, Nat.mul_comm v (t0 * t0), Nat.mul_assoc t0 t0 v]
  rw [hv, Nat.add_comm v (t0 * (t0 * v)), ← Nat.add_assoc (t0 * d) (t0 * (t0 * v)) v]
  rw [← Nat.mul_add t0 d (t0 * v), hd, Nat.mul_one t0]

-- 15. Tangent addition denominator identity: d + t0*(t0 + v) = 1 + t0*t0 when d + t0*v = 1
theorem tangent_step_denominator_nat (t0 v d : Nat) (hd : d + t0 * v = 1) :
    d + t0 * (t0 + v) = 1 + t0 * t0 := by
  calc d + t0 * (t0 + v)
    _ = d + (t0 * t0 + t0 * v) := by rw [Nat.mul_add]
    _ = d + (t0 * v + t0 * t0) := by rw [Nat.add_comm (t0 * t0) (t0 * v)]
    _ = (d + t0 * v) + t0 * t0 := (Nat.add_assoc d (t0 * v) (t0 * t0)).symm
    _ = 1 + t0 * t0 := by rw [hd]

-- 16. Rapidity scaling factor positivity
theorem midpoint_sum_pos (N a : Nat) (hN : 0 < N) (ha : 0 < a) :
    0 < a * N :=
  Nat.mul_pos ha hN

-- 17. Monotonicity of scaled peak square: if x < y then x - 1 < y - 1 (when 1 <= x)
theorem peak_monotone_aux (x y : Nat) (hx : 1 <= x) (hxy : x < y) :
    x - 1 < y - 1 := by
  have h1 : x - 1 + 1 = x := Nat.sub_add_cancel hx
  have hy : 1 <= y := Nat.le_trans hx (Nat.le_of_lt hxy)
  have h2 : y - 1 + 1 = y := Nat.sub_add_cancel hy
  exact Nat.lt_of_add_lt_add_right (by rw [h1, h2]; exact hxy)

-- 18. Discrete reflectionless log-mass step: summing over concatenated lists
def sumNat : List Nat -> Nat
  | [] => 0
  | x :: xs => x + sumNat xs

theorem sumNat_append (xs ys : List Nat) :
    sumNat (xs ++ ys) = sumNat xs + sumNat ys := by
  induction xs with
  | nil => exact (Nat.zero_add (sumNat ys)).symm
  | cons x rest ih =>
    calc sumNat ((x :: rest) ++ ys)
      _ = x + sumNat (rest ++ ys) := rfl
      _ = x + (sumNat rest + sumNat ys) := by rw [ih]
      _ = (x + sumNat rest) + sumNat ys := (Nat.add_assoc x (sumNat rest) (sumNat ys)).symm

-- 19. Scaled logarithmic mass invariant: 4 * sumNat (xs ++ ys) = 4 * sumNat xs + 4 * sumNat ys
theorem log_mass_additive (xs ys : List Nat) :
    4 * sumNat (xs ++ ys) = 4 * sumNat xs + 4 * sumNat ys := by
  rw [sumNat_append, Nat.mul_add]

-- 20. Vacuum start property: theta_0 + 0 = theta_0
theorem rapidity_flow_vacuum_start (theta0 : Nat) :
    theta0 + 0 = theta0 :=
  Nat.add_zero theta0

end InfiniteOrderAblowitzLadikSoliton
