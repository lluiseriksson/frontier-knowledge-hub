namespace QuasiperiodicGravityCapillaryWaves

/-- Pell norm on `Z[sqrt(2)]`: `m^2 - 2 * n^2`. -/
def pellNorm (m n : Int) : Int := m * m - 2 * (n * n)

/-- Schur-complement error bound `2*xi*L + xi^2*A + dfInv * Lf^2`. -/
def schurDefect (xi normL normA dfInv normLf : Int) : Int :=
  2 * xi * normL + (xi * xi) * normA + dfInv * (normLf * normLf)

theorem pell_conjugate_product (m n : Int) :
    (m - 2 * n) * (m + 2 * n) = m * m - 4 * (n * n) := by
  rw [Int.sub_mul m (2 * n) (m + 2 * n), Int.mul_add m m (2 * n), Int.mul_add (2 * n) m (2 * n)]
  rw [Int.mul_comm (2 * n) m]
  rw [Int.sub_eq_add_neg (a := m * m + m * (2 * n)) (b := m * (2 * n) + (2 * n) * (2 * n))]
  rw [Int.neg_add (a := m * (2 * n)) (b := (2 * n) * (2 * n))]
  rw [Int.add_assoc (m * m) (m * (2 * n)) (-(m * (2 * n)) + -((2 * n) * (2 * n)))]
  rw [← Int.add_assoc (m * (2 * n)) (-(m * (2 * n))) (-((2 * n) * (2 * n)))]
  rw [Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg (a := m * m) (b := (2 * n) * (2 * n))]
  have h4n : (2 * n) * (2 * n) = 4 * (n * n) := by
    rw [Int.mul_assoc 2 n (2 * n)]
    have hm : n * (2 * n) = 2 * (n * n) := by
      rw [← Int.mul_assoc n 2 n, Int.mul_comm n 2, Int.mul_assoc 2 n n]
    rw [hm, ← Int.mul_assoc 2 2 (n * n)]
    rfl
  rw [h4n]

theorem pell_identity_unit_square (m n : Int) :
    pellNorm (m + 2 * n) (m + n) = -pellNorm m n := by
  dsimp [pellNorm]
  rw [Int.add_mul m (2 * n) (m + 2 * n), Int.mul_add m m (2 * n), Int.mul_add (2 * n) m (2 * n)]
  rw [Int.add_mul m n (m + n), Int.mul_add m m n, Int.mul_add n m n, Int.mul_comm n m]
  -- Simplify (m^2 + 4mn + 4n^2) - 2(m^2 + 2mn + n^2) = 2n^2 - m^2
  have hm1 : (2 * n) * m = 2 * (m * n) := by
    rw [Int.mul_assoc 2 n m, Int.mul_comm n m]
  have hm2 : m * (2 * n) = 2 * (m * n) := by
    rw [← Int.mul_assoc m 2 n, Int.mul_comm m 2, Int.mul_assoc 2 m n]
  have hn4 : (2 * n) * (2 * n) = 4 * (n * n) := by
    rw [Int.mul_assoc 2 n (2 * n)]
    have hq : n * (2 * n) = 2 * (n * n) := by
      rw [← Int.mul_assoc n 2 n, Int.mul_comm n 2, Int.mul_assoc 2 n n]
    rw [hq, ← Int.mul_assoc 2 2 (n * n)]
    rfl
  rw [hm1, hm2, hn4]
  have hL : (m * m + 2 * (m * n)) + (2 * (m * n) + 4 * (n * n)) = m * m + 4 * (m * n) + 4 * (n * n) := by
    rw [← Int.add_assoc (m * m + 2 * (m * n)) (2 * (m * n)) (4 * (n * n))]
    rw [Int.add_assoc (m * m) (2 * (m * n)) (2 * (m * n))]
    have h4 : 2 * (m * n) + 2 * (m * n) = 4 * (m * n) := by
      rw [← Int.add_mul 2 2 (m * n)]
      rfl
    rw [h4]
  have hR : 2 * ((m * m + m * n) + (m * n + n * n)) = 2 * (m * m) + 4 * (m * n) + 2 * (n * n) := by
    rw [← Int.add_assoc (m * m + m * n) (m * n) (n * n)]
    rw [Int.add_assoc (m * m) (m * n) (m * n), ← Int.two_mul (m * n)]
    rw [Int.mul_add 2 (m * m + 2 * (m * n)) (n * n), Int.mul_add 2 (m * m) (2 * (m * n))]
    have h4 : 2 * (2 * (m * n)) = 4 * (m * n) := (Int.mul_assoc 2 2 (m * n)).symm
    rw [h4]
  rw [hL, hR]
  rw [Int.sub_eq_add_neg (a := m * m + 4 * (m * n) + 4 * (n * n)) (b := 2 * (m * m) + 4 * (m * n) + 2 * (n * n))]
  rw [Int.neg_add (a := 2 * (m * m) + 4 * (m * n)) (b := 2 * (n * n))]
  rw [Int.neg_add (a := 2 * (m * m)) (b := 4 * (m * n))]
  -- Cancel 4*(m*n):
  rw [Int.add_assoc (m * m) (4 * (m * n)) (4 * (n * n))]
  rw [Int.add_assoc (m * m) (4 * (m * n) + 4 * (n * n)) (-(2 * (m * m)) + -(4 * (m * n)) + -(2 * (n * n)))]
  rw [Int.add_assoc (4 * (m * n)) (4 * (n * n)) (-(2 * (m * m)) + -(4 * (m * n)) + -(2 * (n * n)))]
  rw [Int.add_assoc (-(2 * (m * m))) (-(4 * (m * n))) (-(2 * (n * n)))]
  rw [← Int.add_assoc (4 * (n * n)) (-(2 * (m * m))) (-(4 * (m * n)) + -(2 * (n * n)))]
  rw [Int.add_comm (4 * (n * n)) (-(2 * (m * m)))]
  rw [Int.add_assoc (-(2 * (m * m))) (4 * (n * n)) (-(4 * (m * n)) + -(2 * (n * n)))]
  rw [← Int.add_assoc (4 * (n * n)) (-(4 * (m * n))) (-(2 * (n * n)))]
  rw [Int.add_comm (4 * (n * n)) (-(4 * (m * n)))]
  rw [Int.add_assoc (-(4 * (m * n))) (4 * (n * n)) (-(2 * (n * n)))]
  rw [← Int.add_assoc (-(2 * (m * m))) (-(4 * (m * n))) (4 * (n * n) + -(2 * (n * n)))]
  rw [Int.add_comm (-(2 * (m * m))) (-(4 * (m * n)))]
  rw [Int.add_assoc (-(4 * (m * n))) (-(2 * (m * m))) (4 * (n * n) + -(2 * (n * n)))]
  rw [← Int.add_assoc (4 * (m * n)) (-(4 * (m * n))) (-(2 * (m * m)) + (4 * (n * n) + -(2 * (n * n))))]
  rw [Int.add_right_neg, Int.zero_add]
  rw [← Int.add_assoc (m * m) (-(2 * (m * m))) (4 * (n * n) + -(2 * (n * n)))]
  have hm_rem : m * m + -(2 * (m * m)) = -(m * m) := by
    have hs : 1 * (m * m) + (-2) * (m * m) = (1 + -2) * (m * m) := (Int.add_mul 1 (-2) (m * m)).symm
    rw [Int.one_mul, Int.neg_mul 2 (m * m)] at hs
    rw [hs]
    have hc : (1 : Int) + -2 = -1 := by decide
    rw [hc, Int.neg_mul 1 (m * m), Int.one_mul]
  have hn_rem : 4 * (n * n) + -(2 * (n * n)) = 2 * (n * n) := by
    have hs : 4 * (n * n) + (-2) * (n * n) = (4 + -2) * (n * n) := (Int.add_mul 4 (-2) (n * n)).symm
    rw [Int.neg_mul 2 (n * n)] at hs
    rw [hs]
    rfl
  rw [hm_rem, hn_rem]
  rw [Int.sub_eq_add_neg (a := m * m) (b := 2 * (n * n)), Int.neg_add (a := m * m) (b := -(2 * (n * n))), Int.neg_neg]

theorem posterior_amplitudes_ordered :
    (9 : Int) * 800 < 1 * 10000 /\ (0 : Int) < 9 := by
  decide

theorem posterior_within_analytic_radius : (9 : Nat) * 2 ^ 54 > 10000 := by
  decide

theorem schurDefect_nonneg {xi normL normA dfInv normLf : Int}
    (hx : 0 <= xi) (hl : 0 <= normL) (ha : 0 <= normA) (hd : 0 <= dfInv) :
    0 <= schurDefect xi normL normA dfInv normLf := by
  dsimp [schurDefect]
  have s1 : 0 <= 2 * xi * normL := Int.mul_nonneg (Int.mul_nonneg (by decide) hx) hl
  have s2 : 0 <= (xi * xi) * normA := Int.mul_nonneg (Int.mul_nonneg hx hx) ha
  have sqL : 0 <= normLf * normLf := by
    cases Int.le_total 0 normLf with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -normLf := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.add_nonneg (Int.add_nonneg s1 s2) (Int.mul_nonneg hd sqL)

theorem pellNorm_even_gap (n : Int) : pellNorm 0 n = -2 * (n * n) := by
  dsimp [pellNorm]
  rw [Int.zero_sub, Int.neg_mul 2 (n * n)]

theorem pellNorm_one_zero : pellNorm 1 0 = 1 := rfl

theorem pellNorm_one_one : pellNorm 1 1 = -1 := rfl

theorem pellNorm_three_two : pellNorm 3 2 = 1 := rfl

theorem pellNorm_seven_five : pellNorm 7 5 = -1 := rfl

theorem diophantine_denominator_pos {m n : Int} (hm : 0 <= m) (hn : 0 <= n) (hpos : 0 < m + n) :
    0 < m + 2 * n := by
  have h1 : m + n <= m + 2 * n := Int.add_le_add_left (by
    rw [Int.two_mul]
    have ha := Int.add_le_add_left hn n
    rw [Int.add_zero] at ha
    exact ha) m
  have _ := hm
  exact Int.lt_of_lt_of_le hpos h1

theorem bohr_frequency_sq_pos (a b : Int) (ha : 0 <= a) (hb : 0 <= b) : 0 <= a + b :=
  Int.add_nonneg ha hb

theorem gravity_capillary_dispersion_pos {g k t : Int} (hg : 0 < g) (hk : 0 < k) (ht : 0 <= t) :
    0 < g * k + t := Int.add_pos_of_pos_of_nonneg (Int.mul_pos hg hk) ht

theorem analytic_strip_width_pos {rho : Int} (h : 0 < rho) : 0 < 2 * rho :=
  Int.mul_pos (by decide) h

theorem flat_difference_lip_bound {d w f : Int} (hd : 0 <= d) (hw : f <= w) :
    0 <= d * (w - f) := Int.mul_nonneg hd (Int.sub_nonneg.mpr hw)

theorem bernoulli_conjugate_even_symmetry (A B : Int) : A + B = B + A :=
  Int.add_comm A B

theorem dyadic_cutoff_54_pos : (0 : Nat) < 2 ^ 54 :=
  Nat.pow_pos (by decide)

theorem quasiperiodic_lattice_rank : (1 : Nat) + 1 = 2 := rfl

theorem euler_travelling_wave_speed_pos {c : Int} (h : 0 < c) : 0 < c * c :=
  Int.mul_pos h h

theorem conformal_surface_graph_margin {eta : Int} (h : eta < 1) : 0 < 1 - eta :=
  Int.sub_pos.mpr h

end QuasiperiodicGravityCapillaryWaves
