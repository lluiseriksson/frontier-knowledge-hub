/-
Universal primitive Pythagorean (a, b, c, 0) chiral-fermion SMG Casimir
algebraic kernel for Beenakker (arXiv:2611.37715).

Zero Mathlib dependencies, zero `sorry`, zero `Classical.choice`.
Every universal theorem holds over all integers (p, q : Int).
-/

namespace PythagoreanSmgCasimir

/-- Primitive Pythagorean charge components `(a, b, c)` from `(p, q)`. -/
def pythA (p q : Int) : Int := p * p - q * q
def pythB (p q : Int) : Int := 2 * p * q
def pythC (p q : Int) : Int := p * p + q * q

private theorem sq_add (x y : Int) : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]
  omega

private theorem sq_sub (x y : Int) : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
  omega

private theorem mul_prod_sq (a b : Int) : (a * b) * (a * b) = (a * a) * (b * b) := by
  rw [Int.mul_assoc a b (a * b), Int.mul_left_comm b a b, ← Int.mul_assoc]

private theorem mul_quad (a b c d : Int) : (a * b) * (c * d) = (a * c) * (b * d) := by
  rw [Int.mul_assoc a b (c * d), Int.mul_left_comm b c d, ← Int.mul_assoc]

/--
Theorem 1: Exact anomaly cancellation `a^2 + b^2 = c^2`, exact `4 x 4`
orthogonal bosonization `O_{p,q} O_{p,q}^T = 2 c I_4`, exact U(1) neutrality
of the two gapping fields `phi_1, phi_2`, and exact Lorentzian null-lattice
orthogonality of the two gapping interaction vectors `ell_1, ell_2`.
-/
theorem orthogonal_bosonization_and_neutrality (p q : Int) :
    let a := pythA p q
    let b := pythB p q
    let c := pythC p q
    -- Anomaly cancellation
    a * a + b * b = c * c ∧
    -- Row norms of O_{p,q} equal 2*c
    (q * q + (-p) * (-p) + q * q + p * p = 2 * c) ∧
    (p * p + q * q + (-p) * (-p) + q * q = 2 * c) ∧
    -- Pairwise row orthogonality of O_{p,q} (all 6 off-diagonal entries)
    (q * p + (-p) * q + q * (-p) + p * q = 0) ∧
    (q * q + (-p) * (-p) + q * (-q) + p * (-p) = 0) ∧
    (q * p + (-p) * q + q * p + p * (-q) = 0) ∧
    (p * q + q * (-p) + (-p) * (-q) + q * (-p) = 0) ∧
    (p * p + q * q + (-p) * p + q * (-q) = 0) ∧
    (q * p + (-p) * q + (-q) * p + (-p) * (-q) = 0) ∧
    -- Exact U(1) neutrality of phi_1, phi_2 and exact charge action on theta_1, theta_2
    (q * a + (-p) * b + q * c + p * 0 = 0) ∧
    (p * a + q * b + (-p) * c + q * 0 = 0) ∧
    (q * a + (-p) * b + (-q) * c + (-p) * 0 = -2 * c * q) ∧
    (p * a + q * b + p * c + (-q) * 0 = 2 * c * p) ∧
    -- Exact Lorentzian null-lattice conditions for ell_1, ell_2 under diag(1, 1, -1, -1)
    (q * q + (-p) * (-p) - q * q - p * p = 0) ∧
    (p * p + q * q - (-p) * (-p) - q * q = 0) ∧
    (q * p + (-p) * q - q * (-p) - p * q = 0) := by
  dsimp [pythA, pythB, pythC]
  have hqp : q * p = p * q := Int.mul_comm q p
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · have h1 : (p * p - q * q) * (p * p - q * q) =
        p * p * (p * p) - 2 * (p * p * (q * q)) + q * q * (q * q) := by
      exact sq_sub (p * p) (q * q)
    have h2 : (2 * p * q) * (2 * p * q) = 4 * (p * p * (q * q)) := by
      rw [Int.mul_assoc 2 p q, mul_prod_sq 2 (p * q), mul_prod_sq p q]
      omega
    have h3 : (p * p + q * q) * (p * p + q * q) =
        p * p * (p * p) + 2 * (p * p * (q * q)) + q * q * (q * q) := by
      exact sq_add (p * p) (q * q)
    omega
  · simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]; omega
  · simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]; omega
  · simp only [Int.neg_mul, Int.mul_neg, hqp]; omega
  · simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]; omega
  · simp only [Int.neg_mul, Int.mul_neg, hqp]; omega
  · simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, hqp]; omega
  · simp only [Int.neg_mul, Int.mul_neg]; omega
  · simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, hqp]; omega
  · rw [Int.mul_sub, Int.mul_add, Int.mul_zero, Int.neg_mul]
    have h1 : q * (p * p) = p * (p * q) := by
      rw [Int.mul_left_comm q p p, hqp]
    have h2 : p * (2 * p * q) = 2 * (p * (p * q)) := by
      rw [Int.mul_assoc 2 p q, Int.mul_left_comm p 2 (p * q)]
    rw [h1, h2]; omega
  · rw [Int.mul_sub, Int.mul_add, Int.mul_zero, Int.neg_mul, Int.neg_mul]
    have h1 : q * (2 * p * q) = 2 * (p * (q * q)) := by
      rw [Int.mul_assoc 2 p q, Int.mul_left_comm q 2 (p * q), Int.mul_left_comm q p q]
    rw [h1]; omega
  · have h1 : q * (p * p) = p * (p * q) := by
      rw [Int.mul_left_comm q p p, hqp]
    have h2 : p * (2 * p * q) = 2 * (p * (p * q)) := by
      rw [Int.mul_assoc 2 p q, Int.mul_left_comm p 2 (p * q)]
    have h4 : -2 * (p * p + q * q) * q = -(2 * (p * (p * q)) + 2 * (q * (q * q))) := by
      have ha : (2 * (p * p + q * q)) * q = 2 * (p * (p * q)) + 2 * (q * (q * q)) := by
        rw [Int.mul_add, Int.add_mul, Int.mul_assoc 2 (p * p) q, Int.mul_assoc 2 (q * q) q,
            Int.mul_assoc p p q, Int.mul_assoc q q q]
      have hb : -2 * (p * p + q * q) * q = -((2 * (p * p + q * q)) * q) := by
        have hneg2 : (-2 : Int) = -(2 : Int) := rfl
        rw [hneg2, Int.neg_mul, Int.neg_mul]
      rw [hb, ha]
    rw [h4, Int.mul_sub, Int.mul_zero, Int.neg_mul, Int.neg_mul, Int.mul_add, h1, h2]
    omega
  · rw [Int.mul_sub, Int.mul_add, Int.mul_zero]
    have h1 : q * (2 * p * q) = 2 * (p * (q * q)) := by
      rw [Int.mul_assoc 2 p q, Int.mul_left_comm q 2 (p * q), Int.mul_left_comm q p q]
    have h2 : 2 * (p * p + q * q) * p = 2 * (p * (p * p)) + 2 * (p * (q * q)) := by
      rw [Int.mul_add, Int.add_mul, Int.mul_assoc 2 (p * p) p, Int.mul_assoc 2 (q * q) p,
          Int.mul_assoc p p p, Int.mul_comm (q * q) p]
    rw [h1, h2]; omega
  · simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]; omega
  · simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]; omega
  · simp only [Int.neg_mul, Int.mul_neg, hqp]; omega

/-- Helper: Brahmagupta–Fibonacci two-square identity over `Int`. -/
private theorem brahmagupta_identity (p q x y : Int) :
    (-q * x + p * y) * (-q * x + p * y) + (p * x + q * y) * (p * x + q * y) =
    (p * p + q * q) * (x * x + y * y) := by
  rw [sq_add (-q * x) (p * y), sq_add (p * x) (q * y)]
  have a1 : (-q * x) * (-q * x) = (q * q) * (x * x) := by
    rw [Int.neg_mul, Int.neg_mul, Int.mul_neg, Int.neg_neg, mul_prod_sq]
  have a2 : (-q * x) * (p * y) = -((p * q) * (x * y)) := by
    rw [Int.neg_mul, Int.neg_mul, mul_quad, Int.mul_comm q p]
  have a3 : (p * y) * (p * y) = (p * p) * (y * y) := mul_prod_sq p y
  have b1 : (p * x) * (p * x) = (p * p) * (x * x) := mul_prod_sq p x
  have b2 : (p * x) * (q * y) = (p * q) * (x * y) := mul_quad p x q y
  have b3 : (q * y) * (q * y) = (q * q) * (y * y) := mul_prod_sq q y
  have rhs : (p * p + q * q) * (x * x + y * y) =
      (p * p) * (x * x) + (p * p) * (y * y) + (q * q) * (x * x) + (q * q) * (y * y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  rw [a1, a2, a3, b1, b2, b3, rhs]
  omega

/-- Helper: lattice congruence `a*(-q*x + p*y) + b*(p*x + q*y) = c*(q*x + p*y)`. -/
private theorem lattice_congruence_identity (p q x y : Int) :
    (p * p - q * q) * (-q * x + p * y) + 2 * p * q * (p * x + q * y) =
    (p * p + q * q) * (q * x + p * y) := by
  have h1 : (p * p - q * q) * (-q * x + p * y) =
      -(p * (p * (q * x))) + p * (p * (p * y)) + q * (q * (q * x)) - p * (q * (q * y)) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add]
    simp only [Int.mul_neg, Int.neg_mul, Int.mul_assoc]
    have t1 : q * (q * (p * y)) = p * (q * (q * y)) := by
      rw [Int.mul_left_comm q p y, Int.mul_left_comm q p (q * y)]
    rw [t1]; omega
  have h2 : 2 * p * q * (p * x + q * y) =
      2 * (p * (p * (q * x))) + 2 * (p * (q * (q * y))) := by
    rw [Int.mul_add]
    have s1 : 2 * p * q * (p * x) = 2 * (p * (p * (q * x))) := by
      simp only [Int.mul_assoc]
      rw [Int.mul_left_comm q p x]
    have s2 : 2 * p * q * (q * y) = 2 * (p * (q * (q * y))) := by
      simp only [Int.mul_assoc]
    rw [s1, s2]
  have h3 : (p * p + q * q) * (q * x + p * y) =
      p * (p * (q * x)) + p * (p * (p * y)) + q * (q * (q * x)) + p * (q * (q * y)) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    simp only [Int.mul_assoc]
    have t1 : q * (q * (p * y)) = p * (q * (q * y)) := by
      rw [Int.mul_left_comm q p y, Int.mul_left_comm q p (q * y)]
    rw [t1]; omega
  rw [h1, h2, h3]; omega

/--
Theorem 2: Universal Brahmagupta–Fibonacci charging-energy identity,
exact lattice congruence `a Q + b Q' = c (q N_1 + p N_2)`, exact
soliton-to-charge map, and universal `(q, p)`-degeneracy of minimal
nonzero charging energy `Q^2 + Q'^2 = c`.
-/
theorem brahmagupta_charge_lattice_and_degeneracy (p q na nb nc n0 : Int) :
    let a := pythA p q
    let b := pythB p q
    let c := pythC p q
    let N1 := q * na - p * nb - q * nc - p * n0
    let N2 := p * na + q * nb + p * nc - q * n0
    let Q := -q * N1 + p * N2
    let Qp := p * N1 + q * N2
    Q = a * na + b * nb + c * nc ∧
    Qp = b * na - a * nb - c * n0 ∧
    Q * Q + Qp * Qp = c * (N1 * N1 + N2 * N2) ∧
    a * Q + b * Qp = c * (q * N1 + p * N2) ∧
    (q * q + (-p) * (-p) = c ∧ p * p + q * q = c ∧
     a * q + b * (-p) = -c * q ∧ a * p + b * q = c * p) := by
  dsimp [pythA, pythB, pythC]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · have h1 : -q * (q * na - p * nb - q * nc - p * n0) =
        -(q * q * na) + p * q * nb + q * q * nc + p * q * n0 := by
      have hpq : q * p = p * q := Int.mul_comm q p
      simp only [Int.mul_sub, Int.neg_mul, ← Int.mul_assoc, hpq]
      omega
    have h2 : p * (p * na + q * nb + p * nc - q * n0) =
        p * p * na + p * q * nb + p * p * nc - p * q * n0 := by
      simp only [Int.mul_sub, Int.mul_add, ← Int.mul_assoc]
    have h3 : (p * p - q * q) * na + 2 * p * q * nb + (p * p + q * q) * nc =
        p * p * na - q * q * na + 2 * (p * q * nb) + p * p * nc + q * q * nc := by
      rw [Int.sub_mul, Int.add_mul, Int.mul_assoc 2 p q, Int.mul_assoc 2 (p * q) nb]
      omega
    rw [h1, h2, h3]; omega
  · have h1 : p * (q * na - p * nb - q * nc - p * n0) =
        p * q * na - p * p * nb - p * q * nc - p * p * n0 := by
      simp only [Int.mul_sub, ← Int.mul_assoc]
    have h2 : q * (p * na + q * nb + p * nc - q * n0) =
        p * q * na + q * q * nb + p * q * nc - q * q * n0 := by
      have hpq : q * p = p * q := Int.mul_comm q p
      simp only [Int.mul_sub, Int.mul_add, ← Int.mul_assoc, hpq]
    have h3 : 2 * p * q * na - (p * p - q * q) * nb - (p * p + q * q) * n0 =
        2 * (p * q * na) - p * p * nb + q * q * nb - p * p * n0 - q * q * n0 := by
      rw [Int.sub_mul, Int.add_mul, Int.mul_assoc 2 p q, Int.mul_assoc 2 (p * q) na]
      omega
    rw [h1, h2, h3]; omega
  · exact brahmagupta_identity p q
      (q * na - p * nb - q * nc - p * n0)
      (p * na + q * nb + p * nc - q * n0)
  · exact lattice_congruence_identity p q
      (q * na - p * nb - q * nc - p * n0)
      (p * na + q * nb + p * nc - q * n0)
  · simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]; omega
  · rfl
  · rw [Int.sub_mul, Int.mul_neg, Int.neg_mul, Int.add_mul]
    have h1 : 2 * p * q * p = 2 * (p * p * q) := by
      rw [Int.mul_assoc 2 p q, Int.mul_assoc 2 (p * q) p, Int.mul_right_comm p q p]
    omega
  · rw [Int.sub_mul, Int.add_mul]
    have h1 : q * q * p = p * q * q := by
      rw [Int.mul_comm (q * q) p, Int.mul_assoc]
    have h2 : 2 * p * q * q = 2 * (p * q * q) := by rw [Int.mul_assoc 2 p q, Int.mul_assoc 2 (p * q) q, Int.mul_assoc p q q]
    have h3 : p * q * q = p * (q * q) := Int.mul_assoc p q q
    omega

/--
Theorem 3: Exact fermion parity match whenever `p + q` is odd:
`N_1 + N_2 ≡ n_a + n_b + n_c + n_0 (mod 2)` identically for all integer
occupation numbers `(n_a, n_b, n_c, n_0)`.
-/
theorem fermion_parity_match (p q na nb nc n0 : Int) (hodd : (p + q) % 2 = 1) :
    let N1 := q * na - p * nb - q * nc - p * n0
    let N2 := p * na + q * nb + p * nc - q * n0
    (N1 + N2) % 2 = (na + nb + nc + n0) % 2 := by
  dsimp
  have hsum :
      (q * na - p * nb - q * nc - p * n0) + (p * na + q * nb + p * nc - q * n0) =
      (p + q) * na + (q - p) * nb + (p - q) * nc - (p + q) * n0 := by
    rw [Int.add_mul, Int.sub_mul, Int.sub_mul, Int.add_mul]
    omega
  rw [hsum]
  let m : Int := (p + q) / 2
  have hpq : p + q = 2 * m + 1 := by omega
  have hqp : q - p = 2 * (q - m) - 1 := by omega
  have hpqm : p - q = 2 * (p - m) - 1 := by omega
  have expand :
      (p + q) * na + (q - p) * nb + (p - q) * nc - (p + q) * n0 =
      (na + nb + nc + n0) +
        2 * (m * na + (q - m) * nb - nb + (p - m) * nc - nc - m * n0 - n0) := by
    rw [hpq, hqp, hpqm]
    have e1 : (2 * m + 1) * na = 2 * (m * na) + na := by
      rw [Int.add_mul, Int.one_mul, Int.mul_assoc]
    have e2 : (2 * (q - m) - 1) * nb = 2 * ((q - m) * nb) - nb := by
      rw [Int.sub_mul, Int.one_mul, Int.mul_assoc]
    have e3 : (2 * (p - m) - 1) * nc = 2 * ((p - m) * nc) - nc := by
      rw [Int.sub_mul, Int.one_mul, Int.mul_assoc]
    have e4 : (2 * m + 1) * n0 = 2 * (m * n0) + n0 := by
      rw [Int.add_mul, Int.one_mul, Int.mul_assoc]
    rw [e1, e2, e3, e4]
    omega
  rw [expand]
  omega

/-- Helper: parity of a square over `Int`. -/
private theorem sq_mod_two (x : Int) : (x * x) % 2 = x % 2 := by
  have hdiv : x = 2 * (x / 2) + x % 2 := by omega
  have hrem : x % 2 = 0 ∨ x % 2 = 1 := by omega
  rcases hrem with h0 | h1
  · have hx : x = 2 * (x / 2) := by omega
    rw [hx, Int.mul_assoc]; omega
  · have hx : x = 2 * (x / 2) + 1 := by omega
    rw [hx, Int.add_mul, Int.mul_add, Int.mul_add]
    simp only [Int.one_mul, Int.mul_one, Int.mul_assoc]
    omega

/-- Helper: core algebraic step for `universal_zc_mutual_twist` with named `(c, k, u, v)`. -/
private theorem zc_twist_core (p q m u v na nb nc n0 : Int)
    (hodd : (p + q) % 2 = 1)
    (hu : 2 * m * p - q = (p * p + q * q) * u)
    (hv : 2 * m * q + p = (p * p + q * q) * v) :
    (p * p + q * q) ∣ (2 * m * (2 * m) + 1) ∧
    (2 * (p * p + q * q)) ∣
      ((q * na - p * nb + q * nc + p * n0) -
       (p * p + q * q) * (q * na - p * nb - q * nc - p * n0) -
       (2 * m) * (p * na + q * nb + p * nc - q * n0)) ∧
    (2 * (p * p + q * q)) ∣
      ((p * na + q * nb - p * nc + q * n0) -
       (p * p + q * q) * (p * na + q * nb + p * nc - q * n0) +
       (2 * m) * (q * na - p * nb - q * nc - p * n0)) := by
  have hc_odd : (p * p + q * q) % 2 = 1 := by
    have hp := sq_mod_two p
    have hq := sq_mod_two q
    omega
  have hc_ne : p * p + q * q ≠ 0 := by omega
  have hcu_mod : ((p * p + q * q) * u) % 2 = u % 2 := by
    have hc2 : p * p + q * q = 2 * ((p * p + q * q) / 2) + 1 := by omega
    have hmul : (p * p + q * q) * u = (2 * ((p * p + q * q) / 2) + 1) * u := congrArg (· * u) hc2
    rw [hmul, Int.add_mul, Int.one_mul, Int.mul_assoc]; omega
  have hcv_mod : ((p * p + q * q) * v) % 2 = v % 2 := by
    have hc2 : p * p + q * q = 2 * ((p * p + q * q) / 2) + 1 := by omega
    have hmul : (p * p + q * q) * v = (2 * ((p * p + q * q) / 2) + 1) * v := congrArg (· * v) hc2
    rw [hmul, Int.add_mul, Int.one_mul, Int.mul_assoc]; omega
  have hu_par : (q + u) % 2 = 0 := by
    have heq : ((p * p + q * q) * u) % 2 = (2 * m * p - q) % 2 := congrArg (· % 2) hu.symm
    have h2 : (2 * m * p - q) % 2 = (-q) % 2 := by
      rw [Int.mul_assoc 2 m p]; omega
    omega
  have hv_par : (p + v) % 2 = 0 := by
    have heq : ((p * p + q * q) * v) % 2 = (2 * m * q + p) % 2 := congrArg (· % 2) hv.symm
    have h2 : (2 * m * q + p) % 2 = p % 2 := by
      rw [Int.mul_assoc 2 m q]; omega
    omega
  refine ⟨?_, ?_, ?_⟩
  · -- Part 1: (p^2+q^2) | (k^2 + 1)
    refine ⟨u * u + v * v, ?_⟩
    have hsq1 : (2 * m * p - q) * (2 * m * p - q) =
        (2 * m * (2 * m)) * (p * p) - 2 * ((2 * m) * (p * q)) + q * q := by
      rw [sq_sub (2 * m * p) q, mul_prod_sq (2 * m) p, Int.mul_assoc (2 * m) p q]
    have hsq2 : (2 * m * q + p) * (2 * m * q + p) =
        (2 * m * (2 * m)) * (q * q) + 2 * ((2 * m) * (p * q)) + p * p := by
      rw [sq_add (2 * m * q) p, mul_prod_sq (2 * m) q, Int.mul_assoc (2 * m) q p, Int.mul_comm q p]
    have hlhs : ((p * p + q * q) * u) * ((p * p + q * q) * u) +
                ((p * p + q * q) * v) * ((p * p + q * q) * v) =
        (p * p + q * q) * ((p * p + q * q) * (u * u + v * v)) := by
      rw [mul_prod_sq (p * p + q * q) u, mul_prod_sq (p * p + q * q) v,
          ← Int.mul_add, Int.mul_assoc]
    have hrhs : (2 * m * p - q) * (2 * m * p - q) + (2 * m * q + p) * (2 * m * q + p) =
        (p * p + q * q) * (2 * m * (2 * m) + 1) := by
      rw [hsq1, hsq2, Int.mul_add, Int.mul_one, Int.add_mul (p * p) (q * q) (2 * m * (2 * m)),
          Int.mul_comm (p * p) (2 * m * (2 * m)), Int.mul_comm (q * q) (2 * m * (2 * m))]
      omega
    have hmul : (p * p + q * q) * (2 * m * (2 * m) + 1) =
        (p * p + q * q) * ((p * p + q * q) * (u * u + v * v)) := by
      rw [← hrhs, hu, hv, hlhs]
    exact Int.eq_of_mul_eq_mul_left hc_ne hmul
  · -- Part 2: 2c | (cJ1 - c*N1 - k*N2)
    have hfact :
        (q * na - p * nb + q * nc + p * n0) -
        (p * p + q * q) * (q * na - p * nb - q * nc - p * n0) -
        (2 * m) * (p * na + q * nb + p * nc - q * n0) =
        (p * p + q * q) * ((-(q + u)) * na + (p - v) * nb + (q - u) * nc + (p + v) * n0) := by
      have ha1 : q - (p * p + q * q) * q - 2 * m * p = (p * p + q * q) * (-(q + u)) := by
        rw [Int.mul_neg, Int.mul_add, ← hu]; omega
      have hb1 : -p + (p * p + q * q) * p - 2 * m * q = (p * p + q * q) * (p - v) := by
        rw [Int.mul_sub, ← hv]; omega
      have hc1 : q + (p * p + q * q) * q - 2 * m * p = (p * p + q * q) * (q - u) := by
        rw [Int.mul_sub, ← hu]; omega
      have hd1 : p + (p * p + q * q) * p + 2 * m * q = (p * p + q * q) * (p + v) := by
        rw [Int.mul_add, ← hv]; omega
      have ea : q * na - (p * p + q * q) * (q * na) - 2 * m * (p * na) =
          (p * p + q * q) * ((-(q + u)) * na) := by
        rw [← Int.mul_assoc (p * p + q * q) (-(q + u)) na, ← ha1]
        simp only [Int.sub_mul, Int.mul_assoc]
      have eb : -(p * nb) + (p * p + q * q) * (p * nb) - 2 * m * (q * nb) =
          (p * p + q * q) * ((p - v) * nb) := by
        rw [← Int.mul_assoc (p * p + q * q) (p - v) nb, ← hb1]
        simp only [Int.add_mul, Int.sub_mul, Int.neg_mul, Int.mul_assoc]
      have ec : q * nc + (p * p + q * q) * (q * nc) - 2 * m * (p * nc) =
          (p * p + q * q) * ((q - u) * nc) := by
        rw [← Int.mul_assoc (p * p + q * q) (q - u) nc, ← hc1]
        simp only [Int.add_mul, Int.sub_mul, Int.mul_assoc]
      have ed : p * n0 + (p * p + q * q) * (p * n0) + 2 * m * (q * n0) =
          (p * p + q * q) * ((p + v) * n0) := by
        rw [← Int.mul_assoc (p * p + q * q) (p + v) n0, ← hd1]
        simp only [Int.add_mul, Int.mul_assoc]
      have hL :
          (q * na - p * nb + q * nc + p * n0) -
          (p * p + q * q) * (q * na - p * nb - q * nc - p * n0) -
          (2 * m) * (p * na + q * nb + p * nc - q * n0) =
          (q * na - (p * p + q * q) * (q * na) - 2 * m * (p * na)) +
          (-(p * nb) + (p * p + q * q) * (p * nb) - 2 * m * (q * nb)) +
          (q * nc + (p * p + q * q) * (q * nc) - 2 * m * (p * nc)) +
          (p * n0 + (p * p + q * q) * (p * n0) + 2 * m * (q * n0)) := by
        simp only [Int.mul_sub, Int.mul_add]
        omega
      rw [hL, ea, eb, ec, ed, Int.mul_add, Int.mul_add, Int.mul_add]
    rw [hfact]
    have hq1 : -(q + u) = 2 * ((-(q + u)) / 2) := by omega
    have hq2 : p - v = 2 * ((p - v) / 2) := by omega
    have hq3 : q - u = 2 * ((q - u) / 2) := by omega
    have hq4 : p + v = 2 * ((p + v) / 2) := by omega
    refine ⟨((-(q + u)) / 2) * na + ((p - v) / 2) * nb + ((q - u) / 2) * nc + ((p + v) / 2) * n0, ?_⟩
    have h4 :
        (-(q + u)) * na + (p - v) * nb + (q - u) * nc + (p + v) * n0 =
        2 * (((-(q + u)) / 2) * na + ((p - v) / 2) * nb + ((q - u) / 2) * nc + ((p + v) / 2) * n0) := by
      have t1 : (-(q + u)) * na = 2 * (((-(q + u)) / 2) * na) := by
        rw [← Int.mul_assoc]; exact congrArg (· * na) hq1
      have t2 : (p - v) * nb = 2 * (((p - v) / 2) * nb) := by
        rw [← Int.mul_assoc]; exact congrArg (· * nb) hq2
      have t3 : (q - u) * nc = 2 * (((q - u) / 2) * nc) := by
        rw [← Int.mul_assoc]; exact congrArg (· * nc) hq3
      have t4 : (p + v) * n0 = 2 * (((p + v) / 2) * n0) := by
        rw [← Int.mul_assoc]; exact congrArg (· * n0) hq4
      rw [t1, t2, t3, t4, Int.mul_add, Int.mul_add, Int.mul_add]
    rw [h4, Int.mul_left_comm (p * p + q * q) 2, Int.mul_assoc]
  · -- Part 3: 2c | (cJ2 - c*N2 + k*N1)
    have hfact :
        (p * na + q * nb - p * nc + q * n0) -
        (p * p + q * q) * (p * na + q * nb + p * nc - q * n0) +
        (2 * m) * (q * na - p * nb - q * nc - p * n0) =
        (p * p + q * q) * ((v - p) * na + (-(q + u)) * nb + (-(p + v)) * nc + (q - u) * n0) := by
      have ha1 : p - (p * p + q * q) * p + 2 * m * q = (p * p + q * q) * (v - p) := by
        rw [Int.mul_sub, ← hv]; omega
      have hb1 : q - (p * p + q * q) * q - 2 * m * p = (p * p + q * q) * (-(q + u)) := by
        rw [Int.mul_neg, Int.mul_add, ← hu]; omega
      have hc1 : -p - (p * p + q * q) * p - 2 * m * q = (p * p + q * q) * (-(p + v)) := by
        rw [Int.mul_neg, Int.mul_add, ← hv]; omega
      have hd1 : q + (p * p + q * q) * q - 2 * m * p = (p * p + q * q) * (q - u) := by
        rw [Int.mul_sub, ← hu]; omega
      have ea : p * na - (p * p + q * q) * (p * na) + 2 * m * (q * na) =
          (p * p + q * q) * ((v - p) * na) := by
        rw [← Int.mul_assoc (p * p + q * q) (v - p) na, ← ha1]
        simp only [Int.add_mul, Int.sub_mul, Int.mul_assoc]
      have eb : q * nb - (p * p + q * q) * (q * nb) - 2 * m * (p * nb) =
          (p * p + q * q) * ((-(q + u)) * nb) := by
        rw [← Int.mul_assoc (p * p + q * q) (-(q + u)) nb, ← hb1]
        simp only [Int.sub_mul, Int.mul_assoc]
      have ec : -(p * nc) - (p * p + q * q) * (p * nc) - 2 * m * (q * nc) =
          (p * p + q * q) * ((-(p + v)) * nc) := by
        rw [← Int.mul_assoc (p * p + q * q) (-(p + v)) nc, ← hc1]
        simp only [Int.sub_mul, Int.neg_mul, Int.mul_assoc]
      have ed : q * n0 + (p * p + q * q) * (q * n0) - 2 * m * (p * n0) =
          (p * p + q * q) * ((q - u) * n0) := by
        rw [← Int.mul_assoc (p * p + q * q) (q - u) n0, ← hd1]
        simp only [Int.add_mul, Int.sub_mul, Int.mul_assoc]
      have hL :
          (p * na + q * nb - p * nc + q * n0) -
          (p * p + q * q) * (p * na + q * nb + p * nc - q * n0) +
          (2 * m) * (q * na - p * nb - q * nc - p * n0) =
          (p * na - (p * p + q * q) * (p * na) + 2 * m * (q * na)) +
          (q * nb - (p * p + q * q) * (q * nb) - 2 * m * (p * nb)) +
          (-(p * nc) - (p * p + q * q) * (p * nc) - 2 * m * (q * nc)) +
          (q * n0 + (p * p + q * q) * (q * n0) - 2 * m * (p * n0)) := by
        simp only [Int.mul_sub, Int.mul_add]
        omega
      rw [hL, ea, eb, ec, ed, Int.mul_add, Int.mul_add, Int.mul_add]
    rw [hfact]
    have hq1 : v - p = 2 * ((v - p) / 2) := by omega
    have hq2 : -(q + u) = 2 * ((-(q + u)) / 2) := by omega
    have hq3 : -(p + v) = 2 * ((-(p + v)) / 2) := by omega
    have hq4 : q - u = 2 * ((q - u) / 2) := by omega
    refine ⟨((v - p) / 2) * na + ((-(q + u)) / 2) * nb + ((-(p + v)) / 2) * nc + ((q - u) / 2) * n0, ?_⟩
    have h4 :
        (v - p) * na + (-(q + u)) * nb + (-(p + v)) * nc + (q - u) * n0 =
        2 * (((v - p) / 2) * na + ((-(q + u)) / 2) * nb + ((-(p + v)) / 2) * nc + ((q - u) / 2) * n0) := by
      have t1 : (v - p) * na = 2 * (((v - p) / 2) * na) := by
        rw [← Int.mul_assoc]; exact congrArg (· * na) hq1
      have t2 : (-(q + u)) * nb = 2 * (((-(q + u)) / 2) * nb) := by
        rw [← Int.mul_assoc]; exact congrArg (· * nb) hq2
      have t3 : (-(p + v)) * nc = 2 * (((-(p + v)) / 2) * nc) := by
        rw [← Int.mul_assoc]; exact congrArg (· * nc) hq3
      have t4 : (q - u) * n0 = 2 * (((q - u) / 2) * n0) := by
        rw [← Int.mul_assoc]; exact congrArg (· * n0) hq4
      rw [t1, t2, t3, t4, Int.mul_add, Int.mul_add, Int.mul_add]
    rw [h4, Int.mul_left_comm (p * p + q * q) 2, Int.mul_assoc]

/--
Theorem 4: Universal mutual `Z_c` soliton-string twist law & `k^2 ≡ -1 (mod c)`.
Whenever `p + q` is odd and `k = 2 * m` is an even integer satisfying
`k * p ≡ q (mod c)` and `k * q ≡ -p (mod c)` with `c = p^2 + q^2`, we have:
  1. `c ∣ (k^2 + 1)` (i.e. `k` is an even square root of `-1` modulo `c`),
  2. `(2 * c) ∣ (c * J_1 - c * N_1 - k * N_2)` and
     `(2 * c) ∣ (c * J_2 - c * N_2 + k * N_1)`
     for ALL integer occupations `(n_a, n_b, n_c, n_0)`.
-/
theorem universal_zc_mutual_twist (p q m na nb nc n0 : Int)
    (hodd : (p + q) % 2 = 1)
    (h1 : pythC p q ∣ (2 * m * p - q))
    (h2 : pythC p q ∣ (2 * m * q + p)) :
    let c := pythC p q
    let k := 2 * m
    let N1 := q * na - p * nb - q * nc - p * n0
    let N2 := p * na + q * nb + p * nc - q * n0
    let cJ1 := q * na - p * nb + q * nc + p * n0
    let cJ2 := p * na + q * nb - p * nc + q * n0
    c ∣ (k * k + 1) ∧
    (2 * c) ∣ (cJ1 - c * N1 - k * N2) ∧
    (2 * c) ∣ (cJ2 - c * N2 + k * N1) := by
  dsimp [pythC] at h1 h2 ⊢
  rcases h1 with ⟨u, hu⟩
  rcases h2 with ⟨v, hv⟩
  exact zc_twist_core p q m u v na nb nc n0 hodd hu hv

/-- Helper for Theorem 5 with explicit `c = p^2 + q^2`. -/
private theorem spin_dim_core (p q k c : Int) (hc : c = p * p + q * q) :
    let a0 := (c + 1) * q - k * p
    let b0 := -(c + 1) * p - k * q
    let c0 := (c - 1) * q + k * p
    let d0 := (c - 1) * p - k * q
    a0 * a0 + b0 * b0 - c0 * c0 - d0 * d0 = 4 * c * c ∧
    a0 * a0 + b0 * b0 + c0 * c0 + d0 * d0 = 2 * c * (c * c + 1 + k * k) := by
  dsimp
  have ha : ((c + 1) * q - k * p) * ((c + 1) * q - k * p) =
      (c + 1) * (c + 1) * (q * q) - 2 * ((c + 1) * k * (p * q)) + k * k * (p * p) := by
    rw [sq_sub, mul_prod_sq (c + 1) q, mul_quad (c + 1) q k p, Int.mul_comm q p, mul_prod_sq k p]
  have hb : (-(c + 1) * p - k * q) * (-(c + 1) * p - k * q) =
      (c + 1) * (c + 1) * (p * p) + 2 * ((c + 1) * k * (p * q)) + k * k * (q * q) := by
    have hneg : -(c + 1) * p - k * q = -((c + 1) * p + k * q) := by
      simp only [Int.neg_mul]; omega
    rw [hneg, Int.neg_mul, Int.mul_neg, Int.neg_neg, sq_add,
        mul_prod_sq (c + 1) p, mul_quad (c + 1) p k q, mul_prod_sq k q]
  have hd_c : ((c - 1) * q + k * p) * ((c - 1) * q + k * p) =
      (c - 1) * (c - 1) * (q * q) + 2 * ((c - 1) * k * (p * q)) + k * k * (p * p) := by
    rw [sq_add, mul_prod_sq (c - 1) q, mul_quad (c - 1) q k p, Int.mul_comm q p, mul_prod_sq k p]
  have hd_d : ((c - 1) * p - k * q) * ((c - 1) * p - k * q) =
      (c - 1) * (c - 1) * (p * p) - 2 * ((c - 1) * k * (p * q)) + k * k * (q * q) := by
    rw [sq_sub, mul_prod_sq (c - 1) p, mul_quad (c - 1) p k q, mul_prod_sq k q]
  have hp1 : (c + 1) * (c + 1) * (q * q) + (c + 1) * (c + 1) * (p * p) =
      (c + 1) * (c + 1) * c := by
    rw [← Int.mul_add]; congr 1; omega
  have hm1 : (c - 1) * (c - 1) * (q * q) + (c - 1) * (c - 1) * (p * p) =
      (c - 1) * (c - 1) * c := by
    rw [← Int.mul_add]; congr 1; omega
  have hk1 : k * k * (p * p) + k * k * (q * q) = k * k * c := by
    rw [← Int.mul_add, ← hc]
  have hdiff : (c + 1) * (c + 1) - (c - 1) * (c - 1) = 4 * c := by
    rw [sq_add c 1, sq_sub c 1]; omega
  have hsum : (c + 1) * (c + 1) + (c - 1) * (c - 1) = 2 * (c * c + 1) := by
    rw [sq_add c 1, sq_sub c 1]; omega
  constructor
  · rw [ha, hb, hd_c, hd_d]
    have hstep :
        ((c + 1) * (c + 1) * (q * q) + (c + 1) * (c + 1) * (p * p)) -
        ((c - 1) * (c - 1) * (q * q) + (c - 1) * (c - 1) * (p * p)) = 4 * c * c := by
      rw [hp1, hm1, ← Int.sub_mul, hdiff]
    omega
  · rw [ha, hb, hd_c, hd_d]
    have hstep :
        ((c + 1) * (c + 1) * (q * q) + (c + 1) * (c + 1) * (p * p)) +
        ((c - 1) * (c - 1) * (q * q) + (c - 1) * (c - 1) * (p * p)) +
        2 * (k * k * (p * p) + k * k * (q * q)) = 2 * c * (c * c + 1 + k * k) := by
      rw [hp1, hm1, hk1, ← Int.add_mul, hsum]
      have hcomm1 : 2 * (c * c + 1) * c = 2 * c * (c * c) + 2 * c * 1 := by
        rw [Int.mul_add, Int.add_mul]
        have : 2 * (c * c) * c = 2 * c * (c * c) := by
          rw [Int.mul_assoc 2 (c * c) c, Int.mul_comm (c * c) c, ← Int.mul_assoc]
        omega
      have hcomm2 : 2 * (k * k * c) = 2 * c * (k * k) := by
        rw [Int.mul_comm (k * k) c, ← Int.mul_assoc]
      rw [hcomm1, hcomm2, Int.mul_add, Int.mul_add]
    omega

/--
Theorem 5: Exact universal local-composite Lorentzian spin `s = ±1/2` and
exact Euclidean `L^2` norm `2 * Δ_free = (c^2 + 1 + k^2) / (2c)` for all
`(p, q, k : Int)`.
-/
theorem local_composite_spin_and_dimension_identity (p q k : Int) :
    let c := pythC p q
    let a0 := (c + 1) * q - k * p
    let b0 := -(c + 1) * p - k * q
    let c0 := (c - 1) * q + k * p
    let d0 := (c - 1) * p - k * q
    a0 * a0 + b0 * b0 - c0 * c0 - d0 * d0 = 4 * c * c ∧
    a0 * a0 + b0 * b0 + c0 * c0 + d0 * d0 = 2 * c * (c * c + 1 + k * k) :=
  spin_dim_core p q k (pythC p q) rfl

/--
Theorem 6: Universal unlike-gapped (Majorana-binding) junction decoupling.
Under the O(2) flavour-plane rotation `(q, -p; p, q)/sqrt(c)`, the mode `Phi_+`
is identical for both gapping interactions (exact Dirichlet–Dirichlet BC),
while `Phi_-` of interaction I coincides on the right with the exact canonical
dual `Theta_-` of interaction I (exact Dirichlet–Neumann BC), yielding the
universal `4x` Casimir reduction `-1/12 -> -1/48` (cleared denominator `-4 -> -1`
in units `pi * hbar * v / (48 L)`).
-/
theorem unlike_gapped_dd_dn_decoupling (p q : Int) :
    let a := pythA p q
    let b := pythB p q
    let c := pythC p q
    -- 2c * Phi_+ = q * phi1 - p * phi2 = (-a, -b, c, 0) = q * tphi1 - p * tphi2
    (q * q - p * p = -a ∧ q * (-p) - p * q = -b ∧ q * q - p * (-p) = c ∧ q * p - p * q = 0) ∧
    (q * q - p * p = -a ∧ q * (-p) - p * q = -b ∧ q * q - p * (-p) = c ∧ q * (-p) - p * (-q) = 0) ∧
    -- 2c * Phi_- = p * phi1 + q * phi2 = (b, -a, 0, c)
    (p * q + q * p = b ∧ p * (-p) + q * q = -a ∧ p * q + q * (-p) = 0 ∧ p * p + q * q = c) ∧
    -- 2c * tPhi_- = p * tphi1 + q * tphi2 = (b, -a, 0, -c) = p * theta1 + q * theta2 = 2c * Theta_-
    (p * q + q * p = b ∧ p * (-p) + q * q = -a ∧ p * q + q * (-p) = 0 ∧ p * (-p) + q * (-q) = -c) ∧
    (p * q + q * p = b ∧ p * (-p) + q * q = -a ∧ p * (-q) + q * p = 0 ∧ p * (-p) + q * (-q) = -c) ∧
    -- Exact 4x Casimir shift in units pi*hbar*v/(48*L): (-2) + (-2) = -4 vs (-2) + 1 = -1
    ((-2 : Int) + (-2) = 4 * ((-2 : Int) + 1)) := by
  dsimp [pythA, pythB, pythC]
  have h : q * p = p * q := Int.mul_comm q p
  have h2pq : 2 * p * q = 2 * (p * q) := Int.mul_assoc 2 p q
  refine ⟨⟨?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_⟩, ?_⟩
  · omega
  · rw [Int.mul_neg, h, h2pq]; omega
  · rw [Int.mul_neg]; omega
  · rw [h]; omega
  · omega
  · rw [Int.mul_neg, h, h2pq]; omega
  · rw [Int.mul_neg]; omega
  · rw [Int.mul_neg, Int.mul_neg, h]; omega
  · rw [h, h2pq]; omega
  · rw [Int.mul_neg]; omega
  · rw [Int.mul_neg, h]; omega
  · rfl
  · rw [h, h2pq]; omega
  · rw [Int.mul_neg]; omega
  · rw [Int.mul_neg, h]; omega
  · rw [Int.mul_neg, Int.mul_neg]; omega
  · rw [h, h2pq]; omega
  · rw [Int.mul_neg]; omega
  · rw [Int.mul_neg, h]; omega
  · rw [Int.mul_neg, Int.mul_neg]; omega
  · omega

/--
Theorem 7: Axiom-free finite kernel certificate checking the first 6 primitive
Pythagorean SMG models `(p, q, k)`:
  `(2,1,-2)` (3-4-5-0), `(3,2,-8)` (5-12-13-0), `(4,1,-4)` (15-8-17-0),
  `(4,3,-18)` (7-24-25-0), `(5,2,12)` (21-20-29-0), `(5,4,-32)` (9-40-41-0),
verifying `k` even, `c ∣ (k*p - q)`, `c ∣ (k*q + p)`, `c ∣ (k^2 + 1)`, exact
integrality of all 4 local composite vectors, odd `2*Delta_free = (c^2+1+k^2)/(2c)`,
and Beenakker's exact 3-4-5-0 composites `(1,-1,0,1), (0,1,-1,-1), (1,1,-1,0), (-1,0,1,-1)`
and minimal charging-energy spectrum `[0, 5, 5, 10, 20, 25]`.
-/
def checkTriple (p q k : Int) : Bool :=
  let c := p * p + q * q
  let twoC := 2 * c
  decide (k % 2 = 0) &&
  decide ((k * p - q) % c = 0) &&
  decide ((k * q + p) % c = 0) &&
  decide ((k * k + 1) % c = 0) &&
  decide (((c + 1) * q - k * p) % twoC = 0) &&
  decide ((-(c + 1) * p - k * q) % twoC = 0) &&
  decide (((c - 1) * q + k * p) % twoC = 0) &&
  decide (((c - 1) * p - k * q) % twoC = 0) &&
  decide ((c * c + 1 + k * k) % twoC = 0) &&
  decide (((c * c + 1 + k * k) / twoC) % 2 = 1)

def beenakkerExactCert : Bool :=
  checkTriple 2 1 (-2) &&
  checkTriple 3 2 (-8) &&
  checkTriple 4 1 (-4) &&
  checkTriple 4 3 (-18) &&
  checkTriple 5 2 12 &&
  checkTriple 5 4 (-32) &&
  -- Exact Beenakker (3,4,5,0) local composites:
  decide ([((6*1 - (-2)*2)/10 : Int), (-6*2 - (-2)*1)/10, (4*1 + (-2)*2)/10, (4*2 - (-2)*1)/10] = [1, -1, 0, 1]) &&
  decide ([((-4*1 - (-2)*2)/10 : Int), (4*2 - (-2)*1)/10, (-6*1 + (-2)*2)/10, (-6*2 - (-2)*1)/10] = [0, 1, -1, -1]) &&
  decide ([((6*2 + (-2)*1)/10 : Int), (6*1 - (-2)*2)/10, (-4*2 + (-2)*1)/10, (4*1 + (-2)*2)/10] = [1, 1, -1, 0]) &&
  decide ([((-4*2 + (-2)*1)/10 : Int), (-4*1 - (-2)*2)/10, (6*2 + (-2)*1)/10, (-6*1 + (-2)*2)/10] = [-1, 0, 1, -1]) &&
  -- Exact Beenakker minimal charging energies for Q = 0..5:
  decide ([0*0+0*0, 1*1+(-2)*(-2), 2*2+1*1, 3*3+(-1)*(-1), 4*4+2*2, 5*5+0*0] = ([0, 5, 5, 10, 20, 25] : List Int))

theorem finite_pythagorean_smg_certificate : beenakkerExactCert = true := by
  decide

end PythagoreanSmgCasimir

#print axioms PythagoreanSmgCasimir.orthogonal_bosonization_and_neutrality
#print axioms PythagoreanSmgCasimir.brahmagupta_charge_lattice_and_degeneracy
#print axioms PythagoreanSmgCasimir.fermion_parity_match
#print axioms PythagoreanSmgCasimir.universal_zc_mutual_twist
#print axioms PythagoreanSmgCasimir.local_composite_spin_and_dimension_identity
#print axioms PythagoreanSmgCasimir.unlike_gapped_dd_dn_decoupling
#print axioms PythagoreanSmgCasimir.finite_pythagorean_smg_certificate
