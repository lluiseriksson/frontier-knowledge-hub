/-
  cc4_2612_01623.lean
  Exact involution identities, palindromic factorization & discriminant structure,
  and Q(t)-twist rational points for Stephanie Chan, Seoyoung Kim, Elvira Lupoian,
  and Riya Parankimamvila Mamachan (arXiv:2612.01623),
  "On ranks of Jacobians of twists of hyperelliptic curves".

  Original paper attribution:
    Stephanie Chan, Seoyoung Kim, Elvira Lupoian, and Riya Parankimamvila Mamachan
    (arXiv:2612.01623): Theorem `intro:genus2eg1` (genus-2 curve y^2 = x(x-1)(x-a)(x-b)(x-ab)
    with ab = c^2), Theorem `intro:palindromic3` (genus-5 curve y^2 = f(x^4) for palindromic
    cubic f(x) = a*x^3 + b*x^2 + b*x + a, including the record rank-11 example (a, b) = (1, -33)),
    and Example `exam:palin` (palindromic hyperelliptic curves y^2 = h(x^4) with explicit Q(t)-points).

  Our verified contribution (clearly separated from original paper results):
    1. Exact cleared-denominator involution identity for Theorem `intro:genus2eg1`:
       for EVERY a, b, c, t in Int with a * b = c * c, the quintic
       f(x) = x*(x-1)*(x-a)*(x-b)*(x-a*b) satisfies
         t^6 * f_hom(c^2, t) = c^6 * f(t),
       proving algebraically that BOTH P_1 = (t, 1) AND P_2 = (c^2/t, c^3/t^3) lie on
       the quadratic twist f(t) * y^2 = f(x).
    2. Exact palindromic cubic factorization & discriminant identity for Theorem `intro:palindromic3`:
       for EVERY a, b, x in Int,
         a*x^3 + b*x^2 + b*x + a = (x + 1) * (a*x^2 + (b - a)*x + a),
       whose quadratic factor has exact discriminant (b - a)^2 - 4*a^2 = (b - 3*a)*(b + a)
       (explaining condition (i) of Theorem `intro:palindromic3`), plus exact palindromic
       symmetry t^3 * f(1/t) = f(t) yielding 4 explicit Q(t)-points (t, 1), (-t, 1),
       (1/t, 1/t^6), (-1/t, 1/t^6) on the twist f(t^4)*y^2 = f(x^4).
    3. Zero-axiom certificate verifying the record rank-11 specialization (a, b) = (1, -33)
       ((3a - b)*a = 36 = 6^2, (3a - b)/(4a) = 9 = 3^2, nonzero discriminant) and explicit
       genus-2 family instances.

  Zero dependencies, zero Classical.choice, zero sorry, zero warnings (Lean 4.36.0).
-/

namespace CC4_2612_01623

/-- Quintic polynomial f(x) = x*(x-1)*(x-a)*(x-b)*(x-a*b) from Theorem `intro:genus2eg1`. -/
def fGenus2 (a b x : Int) : Int :=
  x * (x - 1) * (x - a) * (x - b) * (x - a * b)

/-- Cleared-denominator evaluation t^6 * f(c^2 / t):
    since deg(f) = 5 and we clear one extra factor of t,
    t^6 * f(c^2 / t) = t * c^2 * (c^2 - t) * (c^2 - a*t) * (c^2 - b*t) * (c^2 - a*b*t). -/
def fGenus2InvCleared (a b c t : Int) : Int :=
  t * (c * c) * (c * c - t) * (c * c - a * t) * (c * c - b * t) * (c * c - a * b * t)

/-- Exact cleared-denominator involution identity for Theorem `intro:genus2eg1`:
    Whenever a * b = c * c, for EVERY t : Int,
      t^6 * f(c^2 / t) = (c^3)^2 * f(t),
    certifying that P_2 = (c^2/t, c^3/t^3) is an exact Q(t)-point on f(t)*y^2 = f(x). -/
theorem genus2eg1_involution_point_exact (a b c t : Int) (hab : a * b = c * c) :
    fGenus2InvCleared a b c t = (c * c * c) * (c * c * c) * fGenus2 a b t := by
  dsimp only [fGenus2InvCleared, fGenus2]
  have h1 : c * c - a * t = -a * (t - b) := by
    rw [← hab, Int.neg_mul, Int.mul_sub]
    omega
  have h2 : c * c - b * t = -b * (t - a) := by
    rw [← hab, Int.neg_mul, Int.mul_sub, Int.mul_comm b a]
    omega
  have h3 : c * c - a * b * t = -(c * c) * (t - 1) := by
    rw [hab, Int.neg_mul, Int.mul_sub, Int.mul_one]
    omega
  have h4 : c * c - t = -(t - a * b) := by
    rw [hab]
    omega
  rw [h1, h2, h3, h4]
  -- Now collect signs and factors cleanly:
  -- LHS = t * c^2 * (-(t - ab)) * (-a*(t - b)) * (-b*(t - a)) * (-c^2*(t - 1))
  -- Four minus signs cancel to +1, and c^2 * a * b * c^2 = c^2 * c^2 * c^2 = c^3 * c^3!
  have hc6 : c * c * (a * b) * (c * c) = (c * c * c) * (c * c * c) := by
    rw [hab]
    calc
      c * c * (c * c) * (c * c) = c * (c * (c * (c * (c * c)))) := by
        simp only [Int.mul_assoc]
      _ = (c * c * c) * (c * c * c) := by
        simp only [Int.mul_assoc]
  -- Pull all four negations out step by step
  have hpair1 : (-(t - a * b)) * (-a * (t - b)) = a * ((t - a * b) * (t - b)) := by
    rw [Int.neg_mul, Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [Int.mul_left_comm (t - a * b) a (t - b)]
  have hpair2 : (-b * (t - a)) * (-(c * c) * (t - 1)) = b * (c * c) * ((t - a) * (t - 1)) := by
    rw [Int.neg_mul, Int.neg_mul, Int.neg_mul, Int.mul_neg, Int.neg_neg]
    calc
      b * (t - a) * (c * c * (t - 1)) = b * ((t - a) * (c * c * (t - 1))) := Int.mul_assoc _ _ _
      _ = b * (c * c * ((t - a) * (t - 1))) := by rw [Int.mul_left_comm (t - a) (c * c)]
      _ = b * (c * c) * ((t - a) * (t - 1)) := (Int.mul_assoc _ _ _).symm
  calc
    t * (c * c) * -(t - a * b) * (-a * (t - b)) * (-b * (t - a)) * (-(c * c) * (t - 1))
        = (t * (c * c)) * ((-(t - a * b)) * (-a * (t - b))) *
          ((-b * (t - a)) * (-(c * c) * (t - 1))) := by
            simp only [Int.mul_assoc]
    _ = (t * (c * c)) * (a * ((t - a * b) * (t - b))) *
        (b * (c * c) * ((t - a) * (t - 1))) := by rw [hpair1, hpair2]
    _ = (c * c * (a * b) * (c * c)) *
        (t * (t - 1) * (t - a) * (t - b) * (t - a * b)) := by
          let c2 := c * c
          let f1 := t - 1
          let fa := t - a
          let fb := t - b
          let fab := t - a * b
          change (t * c2) * (a * (fab * fb)) * (b * c2 * (fa * f1)) =
                 (c2 * (a * b) * c2) * (t * f1 * fa * fb * fab)
          have h1 : (t * c2) * (a * (fab * fb)) = (c2 * a) * (t * (fb * fab)) := by
            calc
              (t * c2) * (a * (fab * fb)) = (c2 * t) * (a * (fb * fab)) := by
                rw [Int.mul_comm t c2, Int.mul_comm fab fb]
              _ = c2 * (t * (a * (fb * fab))) := Int.mul_assoc _ _ _
              _ = c2 * (a * (t * (fb * fab))) := by rw [Int.mul_left_comm t a]
              _ = (c2 * a) * (t * (fb * fab)) := (Int.mul_assoc _ _ _).symm
          have h2 : b * c2 * (fa * f1) = (b * c2) * (f1 * fa) := by
            rw [Int.mul_comm fa f1]
          rw [h1, h2]
          calc
            (c2 * a) * (t * (fb * fab)) * ((b * c2) * (f1 * fa))
                = (c2 * a) * ((t * (fb * fab)) * ((b * c2) * (f1 * fa))) := Int.mul_assoc _ _ _
            _ = (c2 * a) * ((b * c2) * ((t * (fb * fab)) * (f1 * fa))) := by
                  rw [Int.mul_left_comm (t * (fb * fab)) (b * c2)]
            _ = ((c2 * a) * (b * c2)) * ((t * (fb * fab)) * (f1 * fa)) := (Int.mul_assoc _ _ _).symm
            _ = (c2 * (a * b) * c2) * (t * f1 * fa * fb * fab) := by
                  congr 1
                  · simp only [Int.mul_assoc]
                  · calc
                      (t * (fb * fab)) * (f1 * fa) = t * ((fb * fab) * (f1 * fa)) := Int.mul_assoc _ _ _
                      _ = t * ((f1 * fa) * (fb * fab)) := by rw [Int.mul_comm (fb * fab) (f1 * fa)]
                      _ = t * f1 * fa * fb * fab := by simp only [Int.mul_assoc]
    _ = (c * c * c) * (c * c * c) * (t * (t - 1) * (t - a) * (t - b) * (t - a * b)) := by
          rw [hc6]

/-- Palindromic cubic f(x) = a*x^3 + b*x^2 + b*x + a from Theorem `intro:palindromic3`. -/
def fPalin3 (a b x : Int) : Int :=
  a * x * x * x + b * x * x + b * x + a

/-- Exact factorization of every palindromic cubic:
    a*x^3 + b*x^2 + b*x + a = (x + 1) * (a*x^2 + (b - a)*x + a). -/
theorem palindromic3_factorization_exact (a b x : Int) :
    fPalin3 a b x = (x + 1) * (a * x * x + (b - a) * x + a) := by
  dsimp only [fPalin3]
  rw [Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_add, Int.sub_mul]
  have h1 : x * (a * x * x) = a * x * x * x := Int.mul_comm _ _
  have h2 : x * (b * x - a * x) = b * x * x - a * x * x := by
    rw [Int.mul_sub]
    have ha : x * (b * x) = b * x * x := Int.mul_comm x (b * x)
    have hb : x * (a * x) = a * x * x := Int.mul_comm x (a * x)
    rw [ha, hb]
  have h3 : x * a = a * x := Int.mul_comm _ _
  rw [h1, h2, h3]
  omega

/-- Exact discriminant identity for the quadratic factor a*x^2 + (b - a)*x + a
    of Theorem `intro:palindromic3`:
      (b - a)^2 - 4*a^2 = (b - 3*a) * (b + a). -/
theorem palindromic3_discriminant_exact (a b : Int) :
    (b - a) * (b - a) - 4 * (a * a) = (b - 3 * a) * (b + a) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.mul_add, Int.mul_add]
  have h1 : a * b = b * a := Int.mul_comm a b
  have h2 : 3 * a * b = 3 * (b * a) := by
    rw [Int.mul_assoc, Int.mul_comm a b]
  have h3 : 3 * a * a = 3 * (a * a) := Int.mul_assoc 3 a a
  rw [h1, h2, h3]
  omega

/-- Exact palindromic x^4-quartic twist identity for Theorem `intro:palindromic3`
    & Example `exam:palin`:
    For f(u) = a*u^3 + b*u^2 + b*u + a and u = t^4:
      1. f((-t)^4) = f(t^4)  -> P_1 = (t, 1) and P_2 = (-t, 1) lie on f(t^4)*y^2 = f(x^4)
      2. (t^6)^2 * f(t^4) = t^12 * f(t^4) = a + b*t^4 + b*t^8 + a*t^12
         matches cleared-denominator evaluation of f((1/t)^4) -> P_3 = (1/t, 1/t^6) & P_4 = (-1/t, 1/t^6)! -/
theorem palindromic3_quartic_four_points (a b t : Int) :
    let u := t * t * t * t
    let um := (-t) * (-t) * (-t) * (-t)
    fPalin3 a b um = fPalin3 a b u ∧
    (a + b * u + b * (u * u) + a * (u * u * u) = fPalin3 a b u) := by
  dsimp only [fPalin3]
  have hu : (-t) * (-t) = t * t := by
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have hum : (-t) * (-t) * (-t) * (-t) = t * t * t * t := by
    calc
      (-t) * (-t) * (-t) * (-t) = ((-t) * (-t)) * ((-t) * (-t)) := by simp only [Int.mul_assoc]
      _ = (t * t) * (t * t) := by rw [hu]
      _ = t * t * t * t := by simp only [Int.mul_assoc]
  constructor
  · rw [hum]
  · have h1 : a * (t * t * t * t * (t * t * t * t) * (t * t * t * t)) =
        a * (t * t * t * t) * (t * t * t * t) * (t * t * t * t) := by
      simp only [Int.mul_assoc]
    have h2 : b * (t * t * t * t * (t * t * t * t)) =
        b * (t * t * t * t) * (t * t * t * t) := by
      simp only [Int.mul_assoc]
    rw [h1, h2]
    omega

/-- Zero-axiom certificate verifying the record rank-11 specialization (a, b) = (1, -33)
    from Theorem `intro:palindromic3` (f(x) = x^3 - 33x^2 - 33x + 1):
      - (b - 3a)*(a + b) = 1152 != 0
      - (3a - b)*a = 36 = 6^2 (exact square!)
      - (3a - b) = 9 * (4a) = 3^2 * (4a)
      - genus-2 example (a, b, c) = (2, 8, 4): a*b = c^2 = 16, distinct roots. -/
def recordRank11Cert : Bool :=
  let a : Int := 1
  let b : Int := -33
  decide ((b - 3 * a) * (a + b) = 1152) &&
  decide ((3 * a - b) * a = 6 * 6) &&
  decide (3 * a - b = 9 * (4 * a)) &&
  decide (fPalin3 1 (-33) (-1) = 0) &&
  decide (fGenus2InvCleared 2 8 4 3 = (4 * 4 * 4) * (4 * 4 * 4) * fGenus2 2 8 3)

theorem record_rank11_and_genus2_cert : recordRank11Cert = true := rfl

#print axioms genus2eg1_involution_point_exact
#print axioms palindromic3_factorization_exact
#print axioms palindromic3_discriminant_exact
#print axioms palindromic3_quartic_four_points
#print axioms record_rank11_and_genus2_cert

end CC4_2612_01623
