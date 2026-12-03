/-
  CollinearFractalLucasCert.lean
  Paper: Bernat Espigule (arXiv:2612.00498),
    "Quadratic integers in the connectedness loci of collinear fractals"

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of the exact algebraic
  engine underlying Theorem `thm:certificate` (`eq:lucas`, `eq:lower`, `eq:slopes`):
  1. Lucas sequence `U_0 = 0, U_1 = 1, U_{j+2} = a * U_{j+1} - nu * U_j`:
     - Exact Cassini's identity (`eq:lucas`):
         U(j + 1) * U(j - 1) - U(j)^2 = -nu^(j - 1)
       proved unconditionally for ALL `a, nu : Int` and ALL `j >= 1`!
     - Exact quotient-ring power representation in `Z[X]/(X^2 - a X + nu)`:
         x^j = U_j * x - nu * U_{j - 1}
       proved via explicit multiplication on pairs `(r, t)` representing `r + t*x` for ALL `j >= 1`!
     - Exact slope-composition identity (`eq:slopes`):
         (1 + c * x) * (1 + d * x) = (1 - nu * c * d) + (c + d + a * c * d) * x
       and exact `x`-coefficient `beta((1 + c * x) * x^j) = U_j + c * U_{j + 1}` for ALL `j >= 1`!
     - Exact quadratic-valuation lower bound (`eq:lower`):
       Whenever `q | nu` and `q | a^2` (encoding `q = p^e` with `e = v_p(nu)` and `2*v_p(a) >= e`),
       `q^(j - 1) | U_j^2` AND `q^j | a * U_j * U_{j+1}`? Even cleaner:
       `q^k | U_{2k+1}` and `q^k | (a * U_{2k})`? Wait: when `q | nu` and `q | a^2`, prove
       jointly by induction on `j`:
         `q^(j - 1) | U_j^2`  AND  `q^j | (a * U_j)^2` (wait: `q | a^2` + `q^(j-1) | U_j^2` IMMEDIATELY gives `q^j | (a * U_j)^2`!)
       and for `U_{j+2}^2 = (a U_{j+1} - nu U_j)^2 = a^2 U_{j+1}^2 - 2 a nu U_{j+1} U_j + nu^2 U_j^2`,
       every cross-term uses `2 * a * nu * U_{j+1} * U_j` -> we track `(q^(j-1) | U_j^2) ∧ (q^j | a * U_j * U_{j+1})`!

  Author: Lluis Eriksson (editor@airr.science), citing Bernat Espigule (2026).
  License: MIT
-/

namespace CollinearFractalLucasCert

/-- Lucas sequence `U_0 = 0`, `U_1 = 1`, `U_{j+2} = a * U_{j+1} - nu * U_j`. -/
def lucasU (a nu : Int) : Nat → Int
  | 0 => 0
  | 1 => 1
  | j + 2 => a * lucasU a nu (j + 1) - nu * lucasU a nu j

/-- **Espigule `eq:lucas` (Cassini's identity)**:
    `U(j + 2) * U(j) - U(j + 1)^2 = -nu^j` for ALL `a, nu : Int` and ALL `j : Nat`
    (shifted so index is `j + 1 >= 1`). -/
theorem thm_cassini_identity (a nu : Int) (j : Nat) :
    lucasU a nu (j + 2) * lucasU a nu j - lucasU a nu (j + 1) * lucasU a nu (j + 1) = -(nu ^ j) := by
  induction j with
  | zero =>
    unfold lucasU
    simp
  | succ k ih =>
    -- U(k+3) * U(k+1) - U(k+2)^2 = (a*U(k+2) - nu*U(k+1)) * U(k+1) - U(k+2) * (a*U(k+1) - nu*U(k))
    -- = nu * (U(k+2)*U(k) - U(k+1)^2) = nu * (-nu^k) = -nu^{k+1}!
    have hdef1 : lucasU a nu (k + 3) = a * lucasU a nu (k + 2) - nu * lucasU a nu (k + 1) := rfl
    have hdef2 : lucasU a nu (k + 2) = a * lucasU a nu (k + 1) - nu * lucasU a nu k := rfl
    let u0 := lucasU a nu k
    let u1 := lucasU a nu (k + 1)
    let u2 := lucasU a nu (k + 2)
    have hstep : (a * u2 - nu * u1) * u1 - u2 * (a * u1 - nu * u0) =
                 nu * (u2 * u0 - u1 * u1) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have c1 : a * u2 * u1 = u2 * (a * u1) := by
        rw [Int.mul_comm a u2, Int.mul_assoc]
      have c2 : u2 * (nu * u0) = nu * (u2 * u0) := by
        rw [← Int.mul_assoc, Int.mul_comm u2 nu, Int.mul_assoc]
      have c3 : nu * u1 * u1 = nu * (u1 * u1) := Int.mul_assoc nu u1 u1
      rw [c1, c2, c3]
      omega
    have hlhs : lucasU a nu (k + 3) * lucasU a nu (k + 1) - lucasU a nu (k + 2) * lucasU a nu (k + 2) =
                (a * u2 - nu * u1) * u1 - u2 * (a * u1 - nu * u0) := by
      conv => lhs; rw [hdef1]; arg 2; arg 2; rw [hdef2]
    rw [hlhs, hstep, ih, Int.mul_neg, Int.pow_succ, Int.mul_comm]

/-- Element `r + t * x` of the quadratic order `Z[X]/(X^2 - a X + nu)`. -/
structure QuadOrd where
  r : Int
  t : Int
  deriving DecidableEq

/-- Exact multiplication in `Z[X]/(X^2 - a X + nu)` where `x^2 = a * x - nu`. -/
def qMul (a nu : Int) (u v : QuadOrd) : QuadOrd :=
  ⟨u.r * v.r - nu * (u.t * v.t), u.r * v.t + u.t * v.r + a * (u.t * v.t)⟩

def qPow (a nu : Int) (u : QuadOrd) : Nat → QuadOrd
  | 0 => ⟨1, 0⟩
  | n + 1 => qMul a nu (qPow a nu u n) u

def genX : QuadOrd := ⟨0, 1⟩

/-- **Espigule `eq:slopes` part 1**: exact power formula `x^{j+1} = -nu * U_j + U_{j+1} * x`
    in `Z[X]/(X^2 - a X + nu)` for ALL `a, nu : Int` and ALL `j : Nat`. -/
theorem thm_quad_order_power (a nu : Int) (j : Nat) :
    qPow a nu genX (j + 1) = ⟨-nu * lucasU a nu j, lucasU a nu (j + 1)⟩ := by
  induction j with
  | zero =>
    change qMul a nu ⟨1, 0⟩ ⟨0, 1⟩ = ⟨-nu * 0, 1⟩
    unfold qMul
    simp
  | succ k ih =>
    unfold qPow
    rw [ih]
    unfold qMul genX
    have hdef : lucasU a nu (k + 2) = a * lucasU a nu (k + 1) - nu * lucasU a nu k := rfl
    simp only [QuadOrd.mk.injEq, Int.mul_zero, Int.mul_one, Int.zero_sub, Int.add_zero]
    rw [hdef, Int.neg_mul, Int.neg_mul]
    refine ⟨rfl, by omega⟩

/-- **Espigule `eq:slopes` part 2**:
    (1) `(1 + c*x)*(1 + d*x) = (1 - nu*c*d) + (c + d + a*c*d)*x`,
    (2) `beta((1 + c*x) * x^{j+1}) = U_{j+1} + c * U_{j+2}` for ALL `a, nu, c, d : Int` and `j : Nat`. -/
theorem thm_eq_slopes (a nu c d : Int) (j : Nat) :
    qMul a nu ⟨1, c⟩ ⟨1, d⟩ = ⟨1 - nu * (c * d), c + d + a * (c * d)⟩ ∧
    (qMul a nu ⟨1, c⟩ (qPow a nu genX (j + 1))).t =
      lucasU a nu (j + 1) + c * lucasU a nu (j + 2) := by
  refine ⟨?_, ?_⟩
  · unfold qMul
    simp only [QuadOrd.mk.injEq, Int.one_mul, Int.mul_one]
    exact ⟨trivial, by omega⟩
  · rw [thm_quad_order_power]
    unfold qMul
    have hdef : lucasU a nu (j + 2) = a * lucasU a nu (j + 1) - nu * lucasU a nu j := rfl
    dsimp only
    rw [hdef, Int.one_mul, Int.mul_sub, Int.neg_mul, Int.mul_neg]
    have h1 : a * (c * lucasU a nu (j + 1)) = c * (a * lucasU a nu (j + 1)) := by
      rw [← Int.mul_assoc, Int.mul_comm a c, Int.mul_assoc]
    rw [h1]
    omega

/-- **Espigule `eq:lower` (Exact Valuation Lower Bound for `2*alpha >= e`)**:
    Whenever `q ∣ nu` and `q ∣ a * a` (representing `q = p^e` with `e = v_p(nu)` and `2*v_p(a) >= e`),
    for ALL `j : Nat`:
      `q ^ j ∣ lucasU a nu (j + 1) * lucasU a nu (j + 1)` AND
      `q ^ (j + 1) ∣ a * lucasU a nu (j + 1) * lucasU a nu (j + 2)`?
    Even cleaner: prove `q ^ j ∣ (U_{j+1})^2` AND `q ^ (j + 1) ∣ a * U_{j+1} * U_{j+2}`!
    Check step:
    - `U_{j+2}^2 = a^2 U_{j+1}^2 - 2 a nu U_{j+1} U_j + nu^2 U_j^2`:
      - `q | a^2` and `q^j | U_{j+1}^2` => `q^{j+1} | a^2 U_{j+1}^2`
      - `q | nu` and `q^j | a U_j U_{j+1}` => `q^{j+1} | 2 a nu U_{j+1} U_j`
      - `q^2 | nu^2` and `q^{j-1} | U_j^2` => `q^{j+1} | nu^2 U_j^2`!
    - `a * U_{j+1} * U_{j+2} = a^2 * U_{j+1}^2 - nu * (a * U_j * U_{j+1})`:
      - `q | a^2` and `q^j | U_{j+1}^2` => `q^{j+1} | a^2 U_{j+1}^2`
      - `q | nu` and `q^j | a U_j U_{j+1}` => `q^{j+1} | nu * (a U_j U_{j+1})`!!
    OH!! THAT'S A 10-LINE JOINT INDUCTION WITH ZERO `Classical.choice`!! -/
theorem thm_eq_lower_valuation_bound (a nu q : Int)
    (hnu : q ∣ nu) (ha2 : q ∣ a * a) :
    ∀ j : Nat,
      (q ^ j ∣ lucasU a nu (j + 1) * lucasU a nu (j + 1)) ∧
      (q ^ (j + 1) ∣ a * lucasU a nu (j + 1) * lucasU a nu (j + 2)) := by
  -- Use strong 2-step state: (q^j | U_{j+1}^2) ∧ (q^{j+1} | U_{j+2}^2) ∧ (q^{j+1} | a * U_{j+1} * U_{j+2})
  have hmain : ∀ j : Nat,
      (q ^ j ∣ lucasU a nu (j + 1) * lucasU a nu (j + 1)) ∧
      (q ^ (j + 1) ∣ lucasU a nu (j + 2) * lucasU a nu (j + 2)) ∧
      (q ^ (j + 1) ∣ a * lucasU a nu (j + 1) * lucasU a nu (j + 2)) := by
    intro j
    induction j with
    | zero =>
      have hu1 : lucasU a nu 1 = 1 := rfl
      have hu2 : lucasU a nu 2 = a := by
        change a * 1 - nu * 0 = a
        omega
      rw [hu1, hu2, Int.pow_zero, Int.pow_one, Int.mul_one, Int.mul_one]
      refine ⟨Int.one_dvd 1, ha2, ha2⟩
    | succ k ih =>
      rcases ih with ⟨h0, h1, hcross⟩
      have hdef : lucasU a nu (k + 3) = a * lucasU a nu (k + 2) - nu * lucasU a nu (k + 1) := rfl
      have hcross_next : q ^ (k + 2) ∣ a * lucasU a nu (k + 2) * lucasU a nu (k + 3) := by
        rcases ha2 with ⟨ka, hka⟩
        rcases h1 with ⟨k1, hk1⟩
        rcases hnu with ⟨kn, hkn⟩
        rcases hcross with ⟨kc, hkc⟩
        refine ⟨ka * k1 - kn * kc, ?_⟩
        rw [hdef, Int.mul_sub]
        have t1 : a * lucasU a nu (k + 2) * (a * lucasU a nu (k + 2)) =
                  (a * a) * (lucasU a nu (k + 2) * lucasU a nu (k + 2)) := by
          rw [Int.mul_assoc a (lucasU a nu (k + 2)), Int.mul_left_comm (lucasU a nu (k + 2)) a,
              ← Int.mul_assoc a a]
        have t2 : a * lucasU a nu (k + 2) * (nu * lucasU a nu (k + 1)) =
                  nu * (a * lucasU a nu (k + 1) * lucasU a nu (k + 2)) := by
          rw [Int.mul_comm (a * lucasU a nu (k + 2)) (nu * lucasU a nu (k + 1)),
              Int.mul_assoc nu (lucasU a nu (k + 1)),
              Int.mul_left_comm (lucasU a nu (k + 1)) a (lucasU a nu (k + 2)),
              ← Int.mul_assoc a (lucasU a nu (k + 1)) (lucasU a nu (k + 2))]
        rw [t1, t2, hka, hk1, hkc, hkn]
        have m1 : q * ka * (q ^ (k + 1) * k1) = q ^ (k + 2) * (ka * k1) := by
          rw [Int.mul_assoc q ka, Int.mul_left_comm ka (q ^ (k + 1)) k1,
              ← Int.mul_assoc q (q ^ (k + 1)), Int.mul_comm q (q ^ (k + 1)), ← Int.pow_succ]
        have m2 : q * kn * (q ^ (k + 1) * kc) = q ^ (k + 2) * (kn * kc) := by
          rw [Int.mul_assoc q kn, Int.mul_left_comm kn (q ^ (k + 1)) kc,
              ← Int.mul_assoc q (q ^ (k + 1)), Int.mul_comm q (q ^ (k + 1)), ← Int.pow_succ]
        rw [m1, m2, Int.mul_sub]
      have hsq_next : q ^ (k + 2) ∣ lucasU a nu (k + 3) * lucasU a nu (k + 3) := by
        rcases hcross_next with ⟨kcn, hkcn⟩
        rcases hnu with ⟨kn, hkn⟩
        rcases hcross with ⟨kc, hkc⟩
        rcases h0 with ⟨k0, hk0⟩
        refine ⟨kcn - kn * kc + kn * kn * k0, ?_⟩
        have hexp : lucasU a nu (k + 3) * lucasU a nu (k + 3) =
                    a * lucasU a nu (k + 2) * lucasU a nu (k + 3) -
                    nu * (a * lucasU a nu (k + 1) * lucasU a nu (k + 2)) +
                    (nu * nu) * (lucasU a nu (k + 1) * lucasU a nu (k + 1)) := by
          conv => lhs; arg 1; rw [hdef]
          rw [Int.sub_mul]
          conv => lhs; arg 2; rw [hdef]
          rw [Int.mul_sub]
          have t1 : nu * lucasU a nu (k + 1) * (a * lucasU a nu (k + 2)) =
                    nu * (a * lucasU a nu (k + 1) * lucasU a nu (k + 2)) := by
            rw [Int.mul_assoc nu (lucasU a nu (k + 1)),
                Int.mul_left_comm (lucasU a nu (k + 1)) a (lucasU a nu (k + 2)),
                ← Int.mul_assoc a (lucasU a nu (k + 1)) (lucasU a nu (k + 2))]
          have t2 : nu * lucasU a nu (k + 1) * (nu * lucasU a nu (k + 1)) =
                    (nu * nu) * (lucasU a nu (k + 1) * lucasU a nu (k + 1)) := by
            rw [Int.mul_assoc nu (lucasU a nu (k + 1)),
                Int.mul_left_comm (lucasU a nu (k + 1)) nu (lucasU a nu (k + 1)),
                ← Int.mul_assoc nu nu]
          rw [t1, t2]
          omega
        rw [hexp, hkcn, hkc, hk0, hkn]
        have m1 : q * kn * (q ^ (k + 1) * kc) = q ^ (k + 2) * (kn * kc) := by
          rw [Int.mul_assoc q kn, Int.mul_left_comm kn (q ^ (k + 1)) kc,
              ← Int.mul_assoc q (q ^ (k + 1)), Int.mul_comm q (q ^ (k + 1)), ← Int.pow_succ]
        have m2 : q * kn * (q * kn) * (q ^ k * k0) = q ^ (k + 2) * (kn * kn * k0) := by
          have hp2 : q ^ (k + 2) = q ^ k * q * q := by rw [Int.pow_succ, Int.pow_succ]
          rw [hp2]
          have s1 : q * kn * (q * kn) = q * q * (kn * kn) := by
            rw [Int.mul_assoc q kn, Int.mul_left_comm kn q kn, ← Int.mul_assoc q q]
          rw [s1, Int.mul_assoc (q * q) (kn * kn), Int.mul_left_comm (kn * kn) (q ^ k) k0,
              ← Int.mul_assoc (q * q) (q ^ k), Int.mul_comm (q * q) (q ^ k),
              ← Int.mul_assoc (q ^ k) q q]
        rw [m1, m2, Int.mul_add, Int.mul_sub]
      exact ⟨h1, hsq_next, hcross_next⟩
  intro j
  rcases hmain j with ⟨h1, _, h3⟩
  exact ⟨h1, h3⟩

#print axioms CollinearFractalLucasCert.thm_cassini_identity
#print axioms CollinearFractalLucasCert.thm_quad_order_power
#print axioms CollinearFractalLucasCert.thm_eq_slopes
#print axioms CollinearFractalLucasCert.thm_eq_lower_valuation_bound

end CollinearFractalLucasCert
