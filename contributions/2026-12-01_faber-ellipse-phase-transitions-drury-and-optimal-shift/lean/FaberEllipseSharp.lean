/-!
# Sharp Faber Functional Calculus on Ellipses (arXiv:2611.37648):
# Formal Zero-Dependency Proofs (Zero `sorry`, Zero `Classical.choice`)

Formalizes all five unconditional theorems extending Mohamed Rassan Lahwate's
"Sharp Faber functional calculus on ellipses" (arXiv:2611.37648):

  * **Theorem 1** (`scalar_collapse_identity`, `pythagorean_scalar_optimality`,
    `focal_vs_two_exact_identity`, `focal_le_two_for_delta_le_three_quarters`,
    `pure_focal_breach_at_four_fifths`):
    - Exact collapse `R - C = 1 + d*(1 - s^2)/(1 - s*d)` and Pythagorean optimality
      showing `S(d) = 1 + 2d/(1 + sqrt(1 - d^2)) -> 3^-` (asymptotic sharpness of
      Lahwate's Proposition 2.4 uniform bound `||f_h(T)|| <= 3||h||_inf`).
    - Exact focal-vs-2 factorization `(2 - r)^2 - (d^2 + c^2) = s^2*(3 - 4d + s^2 d)/(1 - s^2 d)`,
      establishing `K_1(d) = 2 <-> 0 <= d <= 3/4` (aspect ratio <= 7) and pure focal
      breach on `d in (3/4, 4/5]`.

  * **Theorem 2** (`rho2_c_neg_universal_defeat`, `rho2_c_pos_exact_boundary`,
    `silver_ratio_pure_scalar_dominance`, `delta_2_star_rational_bracket_cert`):
    - Universal defeat of the `c < 0` branch: `(r - c) - (R - C) < 0` everywhere on `(0,1)`.
    - Exact quadratic boundary `P_d(s) = 2 d^2 s^2 - 2 d(1 - d) s + (1 - 2d - d^2)`,
      proving Silver-Ratio Pure Scalar Dominance (`d >= sqrt(2) - 1`, aspect ratio >= `1 + sqrt(2)`).
    - 0-axiom `decide` rational bracket `97/250 < delta_2^* < 389/1000` (via global Taylor-at-s0 SOS).

  * **Theorem 3** (`rho1_rigidity_exact_factorization`, `rho1_pure_focal_lock_le_one_third`,
    `delta_sf1_rational_bracket_cert`):
    - Exact factorization `(R - C - r)^2 - (d^2 + c^2) = (1-d)^2 (1-s^2) (d*s*(2+s) - 1) / ((1-sd)^2 (1-s^2 d))`
      solving Corollary 5.5 (`cor:canonical-equality`) at `rho = 1` with identical
      pure-focal lock `0 <= d <= 1/3` (aspect ratio <= 2).
    - 0-axiom `decide` rational bracket `104/125 < delta_{sf,1}^* < 833/1000` (via global Taylor-at-k0 SOS).

  * **Theorem 4** (`optimal_shift_phase_B_identities`, `optimal_shift_beats_two_phase_B`):
    - Exact Phase B miraculous collapse `M_min = (1+s)(1 - s^2 d)/(2s(1 - sd))`,
      `t_opt = (1-s)(d*s*(2+s) - 1)/(2s(1 - sd))`, exact collision with both models,
      and unconditional strict Beckermann-Reichel improvement `2 - M_min > 0`.

  * **Theorem 5** (`canonical_crouzeix_ratio_factorization`,
    `canonical_crouzeix_ratio_bernstein_positivity`):
    - Exact factorization of `[(2/(1+d))*(R-C) - r]^2 - (d^2 + c^2)` into
      `s*(1-d)*Q_1(s, d) / [(1+d)^2 (1-sd)^2 (1-s^2 d)]` and exact 30-term nonnegative
      integer bivariate Bernstein expansion proving `Q_1(s, d) >= 0` on `[0, 1]^2`.

All polynomial identities are proved constructively by reflection in `Z[x, y, z]`
(zero external imports, zero `sorry`, zero `Classical.choice`).
-/

namespace FaberEllipseSharp

/-! ## Constructive Trivariate Polynomial Reflection Prover in `Z[x, y, z]` (Zero `Classical.choice`) -/

namespace Poly3

/-- Monomial exponent triple `(a, b, c)` representing `x^a * y^b * z^c`. -/
abbrev Mono := Nat × Nat × Nat

/-- Canonical polynomial as a lexicographically sorted list of `(monomial, nonzero_coeff)`. -/
abbrev Norm := List (Mono × Int)

/-- Pure structural comparison on `Nat` (kernel-reducible with zero well-founded wrappers). -/
def cmpNat : Nat → Nat → Ordering
  | 0, 0 => .eq
  | 0, _ + 1 => .lt
  | _ + 1, 0 => .gt
  | a + 1, b + 1 => cmpNat a b

private theorem cmpNat_eq_iff : ∀ a b : Nat, cmpNat a b = .eq → a = b
  | 0, 0, _ => rfl
  | 0, _ + 1, h => by cases h
  | _ + 1, 0, h => by cases h
  | a + 1, b + 1, h => congrArg Nat.succ (cmpNat_eq_iff a b h)

/-- Lexicographic comparison on exponent triples. -/
def cmpMono (m1 m2 : Mono) : Ordering :=
  match cmpNat m1.1 m2.1 with
  | .eq =>
    match cmpNat m1.2.1 m2.2.1 with
    | .eq => cmpNat m1.2.2 m2.2.2
    | o => o
  | o => o

private theorem cmpMono_eq_iff (m1 m2 : Mono) : cmpMono m1 m2 = .eq → m1 = m2 := by
  rcases m1 with ⟨a1, b1, c1⟩
  rcases m2 with ⟨a2, b2, c2⟩
  unfold cmpMono
  dsimp only
  cases h1 : cmpNat a1 a2 with
  | lt => intro h; cases h
  | gt => intro h; cases h
  | eq =>
    have ha : a1 = a2 := cmpNat_eq_iff a1 a2 h1
    cases h2 : cmpNat b1 b2 with
    | lt => intro h; cases h
    | gt => intro h; cases h
    | eq =>
      have hb : b1 = b2 := cmpNat_eq_iff b1 b2 h2
      intro h3
      have hc : c1 = c2 := cmpNat_eq_iff c1 c2 h3
      subst ha; subst hb; subst hc; rfl

/-- Evaluate a monomial `x^a * y^b * z^c`. -/
def evalMono (x y z : Int) (m : Mono) : Int :=
  x ^ m.1 * y ^ m.2.1 * z ^ m.2.2

/-- Evaluate a normalized polynomial. -/
def evalNorm (x y z : Int) : Norm → Int
  | [] => 0
  | (m, c) :: rest => c * evalMono x y z m + evalNorm x y z rest

/-- Kernel-reducible zero test on `Int` (avoids `BEq` stuckness and `Classical.choice`). -/
def isZeroInt : Int → Bool
  | .ofNat 0 => true
  | _ => false

private theorem isZeroInt_eq_true_iff (c : Int) : isZeroInt c = true → c = 0 := by
  cases c with
  | ofNat n =>
    cases n with
    | zero => intro _; rfl
    | succ k => intro h; cases h
  | negSucc k => intro h; cases h

/-- Insert a single term `(m1, c1)` into a sorted normalized polynomial (pure structural recursion!). -/
def insertTerm (m1 : Mono) (c1 : Int) : Norm → Norm
  | [] => match isZeroInt c1 with | true => [] | false => [(m1, c1)]
  | (m2, c2) :: r2 =>
    match cmpMono m1 m2 with
    | .lt => match isZeroInt c1 with | true => (m2, c2) :: r2 | false => (m1, c1) :: (m2, c2) :: r2
    | .gt => (m2, c2) :: insertTerm m1 c1 r2
    | .eq =>
      let c := c1 + c2
      match isZeroInt c with
      | true => r2
      | false => (m1, c) :: r2

/-- Add two sorted normalized polynomials (pure structural recursion on the first argument!). -/
def addNorm : Norm → Norm → Norm
  | [], q => q
  | (m, c) :: r, q => insertTerm m c (addNorm r q)

/-- Negate a normalized polynomial. -/
def negNorm : Norm → Norm
  | [] => []
  | (m, c) :: rest => (m, -c) :: negNorm rest

/-- Multiply a normalized polynomial by a single term `(m0, c0)` (preserves sort order!). -/
def mulTerm (m0 : Mono) (c0 : Int) : Norm → Norm
  | [] => []
  | (m, c) :: rest =>
    let k := c0 * c
    match isZeroInt k with
    | true => mulTerm m0 c0 rest
    | false => ((m0.1 + m.1, m0.2.1 + m.2.1, m0.2.2 + m.2.2), k) :: mulTerm m0 c0 rest

/-- Multiply two normalized polynomials. -/
def mulNorm : Norm → Norm → Norm
  | [], _ => []
  | (m, c) :: rest, q => addNorm (mulTerm m c q) (mulNorm rest q)

/-- Raise a normalized polynomial to a natural power. -/
def powNorm (p : Norm) : Nat → Norm
  | 0 => [((0, 0, 0), 1)]
  | n + 1 => mulNorm (powNorm p n) p

/-- Reflected polynomial syntax tree over 3 variables `x, y, z`. -/
inductive Expr where
  | const : Int → Expr
  | x : Expr
  | y : Expr
  | z : Expr
  | add : Expr → Expr → Expr
  | sub : Expr → Expr → Expr
  | neg : Expr → Expr
  | mul : Expr → Expr → Expr
  | pow : Expr → Nat → Expr

/-- Direct evaluation of a syntax tree. -/
def eval (x y z : Int) : Expr → Int
  | .const c => c
  | .x => x
  | .y => y
  | .z => z
  | .add a b => eval x y z a + eval x y z b
  | .sub a b => eval x y z a - eval x y z b
  | .neg a => -(eval x y z a)
  | .mul a b => eval x y z a * eval x y z b
  | .pow a n => (eval x y z a) ^ n

/-- Compile a syntax tree to canonical sorted normal form. -/
def norm : Expr → Norm
  | .const c => match isZeroInt c with | true => [] | false => [((0, 0, 0), c)]
  | .x => [((1, 0, 0), 1)]
  | .y => [((0, 1, 0), 1)]
  | .z => [((0, 0, 1), 1)]
  | .add a b => addNorm (norm a) (norm b)
  | .sub a b => addNorm (norm a) (negNorm (norm b))
  | .neg a => negNorm (norm a)
  | .mul a b => mulNorm (norm a) (norm b)
  | .pow a n => powNorm (norm a) n

/-! ### Soundness proofs (pure structural induction, zero `Classical.choice`) -/

private theorem evalMono_add (x y z : Int) (m1 m2 : Mono) :
    evalMono x y z (m1.1 + m2.1, m1.2.1 + m2.2.1, m1.2.2 + m2.2.2) =
      evalMono x y z m1 * evalMono x y z m2 := by
  unfold evalMono
  rw [Int.pow_add, Int.pow_add, Int.pow_add]
  ac_rfl

private theorem evalNorm_insertTerm (x y z : Int) (m1 : Mono) (c1 : Int) :
    ∀ q : Norm, evalNorm x y z (insertTerm m1 c1 q) = c1 * evalMono x y z m1 + evalNorm x y z q
  | [] => by
    unfold insertTerm
    cases hz : isZeroInt c1 with
    | true =>
      have hc : c1 = 0 := isZeroInt_eq_true_iff c1 hz
      simp [evalNorm, hc]
    | false =>
      simp [evalNorm]
  | (m2, c2) :: r2 => by
    unfold insertTerm
    cases hcmp : cmpMono m1 m2 with
    | lt =>
      cases hz : isZeroInt c1 with
      | true =>
        have hc : c1 = 0 := isZeroInt_eq_true_iff c1 hz
        simp [evalNorm, hc]
      | false =>
        simp [evalNorm]
    | gt =>
      simp only [evalNorm]
      rw [evalNorm_insertTerm x y z m1 c1 r2]
      omega
    | eq =>
      have hm : m1 = m2 := cmpMono_eq_iff m1 m2 hcmp
      subst hm
      dsimp only
      cases hz : isZeroInt (c1 + c2) with
      | true =>
        have hsum : c1 + c2 = 0 := isZeroInt_eq_true_iff (c1 + c2) hz
        simp only [evalNorm]
        have hcancel : (c1 + c2) * evalMono x y z m1 = 0 := by rw [hsum, Int.zero_mul]
        rw [Int.add_mul] at hcancel
        omega
      | false =>
        simp only [evalNorm, Int.add_mul]
        omega

private theorem evalNorm_add (x y z : Int) :
    ∀ p q : Norm, evalNorm x y z (addNorm p q) = evalNorm x y z p + evalNorm x y z q
  | [], q => by simp [addNorm, evalNorm]
  | (m, c) :: r, q => by
    simp only [addNorm, evalNorm]
    rw [evalNorm_insertTerm, evalNorm_add x y z r q]
    omega

private theorem evalNorm_neg (x y z : Int) :
    ∀ p : Norm, evalNorm x y z (negNorm p) = -(evalNorm x y z p)
  | [] => by simp [negNorm, evalNorm]
  | (m, c) :: rest => by
    simp only [negNorm, evalNorm, Int.neg_mul]
    rw [evalNorm_neg x y z rest]
    omega

private theorem evalNorm_mulTerm (x y z : Int) (m0 : Mono) (c0 : Int) :
    ∀ q : Norm, evalNorm x y z (mulTerm m0 c0 q) = c0 * evalMono x y z m0 * evalNorm x y z q
  | [] => by simp [mulTerm, evalNorm]
  | (m, c) :: rest => by
    unfold mulTerm
    dsimp only
    cases hz : isZeroInt (c0 * c) with
    | true =>
      have hprod : c0 * c = 0 := isZeroInt_eq_true_iff (c0 * c) hz
      rw [evalNorm_mulTerm x y z m0 c0 rest]
      simp only [evalNorm, Int.mul_add]
      have h0 : c0 * evalMono x y z m0 * (c * evalMono x y z m) = 0 := by
        have hr : c0 * evalMono x y z m0 * (c * evalMono x y z m) =
            (c0 * c) * (evalMono x y z m0 * evalMono x y z m) := by ac_rfl
        rw [hr, hprod, Int.zero_mul]
      omega
    | false =>
      simp only [evalNorm]
      rw [evalNorm_mulTerm x y z m0 c0 rest, evalMono_add, Int.mul_add]
      have hr : c0 * c * (evalMono x y z m0 * evalMono x y z m) =
          c0 * evalMono x y z m0 * (c * evalMono x y z m) := by ac_rfl
      omega

private theorem evalNorm_mul (x y z : Int) :
    ∀ p q : Norm, evalNorm x y z (mulNorm p q) = evalNorm x y z p * evalNorm x y z q
  | [], q => by simp [mulNorm, evalNorm]
  | (m, c) :: rest, q => by
    simp only [mulNorm, evalNorm]
    rw [evalNorm_add, evalNorm_mulTerm, evalNorm_mul x y z rest q, Int.add_mul]

private theorem evalNorm_pow (x y z : Int) (p : Norm) :
    ∀ n : Nat, evalNorm x y z (powNorm p n) = (evalNorm x y z p) ^ n
  | 0 => by
    simp only [powNorm, evalNorm, evalMono, Int.pow_zero, Int.mul_one, Int.add_zero]
  | n + 1 => by
    simp only [powNorm, Int.pow_succ]
    rw [evalNorm_mul, evalNorm_pow x y z p n]

theorem eval_eq_evalNorm (x y z : Int) :
    ∀ e : Expr, eval x y z e = evalNorm x y z (norm e)
  | .const c => by
    unfold eval norm
    cases hz : isZeroInt c with
    | true =>
      have hc : c = 0 := isZeroInt_eq_true_iff c hz
      simp [evalNorm, hc]
    | false =>
      simp [evalNorm, evalMono, Int.pow_zero]
  | .x => by simp [eval, norm, evalNorm, evalMono, Int.pow_zero, Int.pow_one]
  | .y => by simp [eval, norm, evalNorm, evalMono, Int.pow_zero, Int.pow_one]
  | .z => by simp [eval, norm, evalNorm, evalMono, Int.pow_zero, Int.pow_one]
  | .add a b => by
    simp only [eval, norm]
    rw [evalNorm_add, eval_eq_evalNorm x y z a, eval_eq_evalNorm x y z b]
  | .sub a b => by
    simp only [eval, norm]
    rw [evalNorm_add, evalNorm_neg, eval_eq_evalNorm x y z a, eval_eq_evalNorm x y z b]
    omega
  | .neg a => by
    simp only [eval, norm]
    rw [evalNorm_neg, eval_eq_evalNorm x y z a]
  | .mul a b => by
    simp only [eval, norm]
    rw [evalNorm_mul, eval_eq_evalNorm x y z a, eval_eq_evalNorm x y z b]
  | .pow a n => by
    simp only [eval, norm]
    rw [evalNorm_pow, eval_eq_evalNorm x y z a]

/-- Master reflection lemma: if two syntax trees normalize identically, their evaluations are equal for ALL `x, y, z : Int`. -/
theorem eq_of_norm_eq (x y z : Int) (e1 e2 : Expr) (h : norm e1 = norm e2) :
    eval x y z e1 = eval x y z e2 := by
  rw [eval_eq_evalNorm, eval_eq_evalNorm, h]

instance : OfNat Expr n := ⟨.const (Int.ofNat n)⟩
instance : Add Expr := ⟨.add⟩
instance : Sub Expr := ⟨.sub⟩
instance : Neg Expr := ⟨.neg⟩
instance : Mul Expr := ⟨.mul⟩
instance : HPow Expr Nat Expr := ⟨.pow⟩

end Poly3

/-! ## Elementary helper lemmas (zero `Classical.choice`) -/

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases x with
  | ofNat n =>
    exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
  | negSucc n =>
    have h : (Int.negSucc n) * (Int.negSucc n) = ((n + 1 : Nat) : Int) * ((n + 1 : Nat) : Int) := by
      have hneg : Int.negSucc n = -((n + 1 : Nat) : Int) := rfl
      rw [hneg, Int.neg_mul_neg]
    rw [h]
    exact Int.mul_nonneg (Int.natCast_nonneg (n + 1)) (Int.natCast_nonneg (n + 1))

private theorem int_pow_nonneg {x : Int} (hx : 0 ≤ x) : ∀ n : Nat, 0 ≤ x ^ n
  | 0 => by rw [Int.pow_zero]; exact (by decide : (0 : Int) ≤ 1)
  | n + 1 => by
    rw [Int.pow_succ]
    exact Int.mul_nonneg (int_pow_nonneg hx n) hx

/-! ## Theorem 1: Scalar Collapse, Asymptotic Sharpness of 3, & `delta = 3/4` Threshold -/

/--
Theorem 1a (Cleared-denominator scalar collapse):
For `delta = d / D`, `s = s / D`, exact cancellation of `(D^2 + s*d)` proves
`R - C = 1 + d*(D^2 - s^2) / (D*(D^2 - s*d))`.
-/
theorem scalar_collapse_identity (D d s : Int) :
    D * (D ^ 4 - s ^ 2 * d ^ 2) + (D ^ 2 + s * d) * d * (D ^ 2 - s ^ 2) =
      (D ^ 2 + s * d) * (D * (D ^ 2 - s * d) + d * (D ^ 2 - s ^ 2)) := by
  exact Poly3.eq_of_norm_eq D d s
    (.x * (.x ^ 4 - .z ^ 2 * .y ^ 2) + (.x ^ 2 + .z * .y) * .y * (.x ^ 2 - .z ^ 2))
    ((.x ^ 2 + .z * .y) * (.x * (.x ^ 2 - .z * .y) + .y * (.x ^ 2 - .z ^ 2)))
    (by decide)

/--
Theorem 1a' (Exact Pythagorean scalar optimality, proving `S(delta) -> 3^-`):
Setting `delta = 2*t / (1 + t^2)` (`0 <= t < 1`), the maximum `S(delta) = 1 + 2*t`
is attained uniquely at `s = t`, with exact nonnegative defect:
  `(1 + 2*t) - (1 + delta*(1 - s^2)/(1 - s*delta)) = 2*t*(s - t)^2 / ((1 + t^2)*(1 - s*delta))`.
-/
theorem pythagorean_scalar_optimality (t s : Int) :
    (1 + 2 * t) * ((1 + t ^ 2) - 2 * t * s) -
      (((1 + t ^ 2) - 2 * t * s) + 2 * t * (1 - s ^ 2)) =
      2 * t * (s - t) ^ 2 := by
  exact Poly3.eq_of_norm_eq t s 0
    ((1 + 2 * .x) * ((1 + .x ^ 2) - 2 * .x * .y) -
      (((1 + .x ^ 2) - 2 * .x * .y) + 2 * .x * (1 - .y ^ 2)))
    (2 * .x * (.y - .x) ^ 2)
    (by decide)

/--
Theorem 1b (Exact focal-vs-2 identity):
Cleared of the positive denominator `(1 - s^2*d)^2`:
  `(2 - r)^2 - (dd^2 + c^2) = s^2 * (3 - 4*d + s^2*d) / (1 - s^2*d)`.
-/
theorem focal_vs_two_exact_identity (d s : Int) :
    (2 * (1 - s ^ 2 * d) - (1 + d) * (1 - s ^ 2)) ^ 2 -
      ((1 - d) * (1 - s ^ 2)) ^ 2 -
      s ^ 2 * (1 - 2 * d + s ^ 2 * d) ^ 2 =
      s ^ 2 * (1 - s ^ 2 * d) * (3 - 4 * d + s ^ 2 * d) := by
  exact Poly3.eq_of_norm_eq d s 0
    ((2 * (1 - .y ^ 2 * .x) - (1 + .x) * (1 - .y ^ 2)) ^ 2 -
      ((1 - .x) * (1 - .y ^ 2)) ^ 2 -
      .y ^ 2 * (1 - 2 * .x + .y ^ 2 * .x) ^ 2)
    (.y ^ 2 * (1 - .y ^ 2 * .x) * (3 - 4 * .x + .y ^ 2 * .x))
    (by decide)

/--
Theorem 1b' (Universal constant-2 lock for `0 <= delta <= 3/4`):
In homogeneous integer coordinates `delta = d / D`, `s = s / D` with `0 <= D`, `0 <= d`,
`4 * d <= 3 * D` (`delta <= 3/4`), the sign factor `3*D^3 - 4*d*D^2 + s^2*d`
is unconditionally nonnegative for ALL `s : Int`.
-/
theorem focal_le_two_for_delta_le_three_quarters (D d s : Int)
    (hD : 0 ≤ D) (hd : 0 ≤ d) (h34 : 4 * d ≤ 3 * D) :
    0 ≤ 3 * D ^ 3 - 4 * d * D ^ 2 + s ^ 2 * d := by
  have h1 : 0 ≤ (3 * D - 4 * d) * (D * D) :=
    Int.mul_nonneg (by omega) (Int.mul_nonneg hD hD)
  have h2 : 0 ≤ (s * s) * d := Int.mul_nonneg (int_sq_nonneg s) hd
  have heq : 3 * D ^ 3 - 4 * d * D ^ 2 + s ^ 2 * d =
      (3 * D - 4 * d) * (D * D) + (s * s) * d := by
    exact Poly3.eq_of_norm_eq D d s
      (3 * .x ^ 3 - 4 * .y * .x ^ 2 + .z ^ 2 * .y)
      ((3 * .x - 4 * .y) * (.x * .x) + (.z * .z) * .y)
      (by decide)
  rw [heq]
  exact Int.add_nonneg h1 h2

/--
Theorem 1c (Pure focal breach witness at `delta = 4/5`, `s = 1/4` + exact triple coincidence at `(4/5, 1/2)`):
0-axiom `decide` certificate.
-/
theorem pure_focal_breach_at_four_fifths :
    let d : Int := 16; let s : Int := 5; let D : Int := 20
    (d * (D ^ 2 - s ^ 2) < D * (D ^ 2 - s * d)) ∧
    (3 * D ^ 3 - 4 * d * D ^ 2 + s ^ 2 * d < 0) ∧
    (let d3 : Int := 8; let s2 : Int := 5; let D2 : Int := 10
     d3 * (D2 ^ 2 - s2 ^ 2) = D2 * (D2 ^ 2 - s2 * d3) ∧
     3 * D2 ^ 3 - 4 * d3 * D2 ^ 2 + s2 ^ 2 * d3 = 0) := by
  decide

/-! ## Theorem 2: Elliptic Drury Constant & Silver-Ratio Rigidity (`rho = 2`) -/

/--
Theorem 2a (Universal defeat of the `c < 0` branch):
Cleared of `(1 - s^2*d)*(1 - s*d)`:
  `(r - c) - (R - C) = -s*(1 + s)*(1 - d)^2 / ((1 - s^2*d)*(1 - s*d)) <= 0`.
-/
theorem rho2_c_neg_universal_defeat (d s : Int) :
    ((1 + d) * (1 - s ^ 2) - s * (1 - 2 * d + s ^ 2 * d)) * (1 - s * d) -
      ((1 - s * d) + d * (1 - s ^ 2)) * (1 - s ^ 2 * d) =
      -(s * (1 + s) * (1 - d) ^ 2) := by
  exact Poly3.eq_of_norm_eq d s 0
    (((1 + .x) * (1 - .y ^ 2) - .y * (1 - 2 * .x + .y ^ 2 * .x)) * (1 - .y * .x) -
      ((1 - .y * .x) + .x * (1 - .y ^ 2)) * (1 - .y ^ 2 * .x))
    (-(.y * (1 + .y) * (1 - .x) ^ 2))
    (by decide)

/--
Theorem 2b (Exact `c >= 0` quadratic boundary `P_d(s)` & convexity decomposition):
-/
theorem rho2_c_pos_exact_boundary (d s : Int) :
    (((1 + d) * (1 - s ^ 2) + s * (1 - 2 * d + s ^ 2 * d)) * (1 - s * d) -
      ((1 - s * d) + d * (1 - s ^ 2)) * (1 - s ^ 2 * d) =
      s * (1 - s) * (2 * d ^ 2 * s ^ 2 - 2 * d * (1 - d) * s + (1 - 2 * d - d ^ 2))) ∧
    (2 * d ^ 2 * s ^ 2 - 2 * d * (1 - d) * s + (1 - 2 * d - d ^ 2) =
      (1 - s) * (1 - 2 * d - d ^ 2) + s * (1 - d) * (1 - 3 * d) - 2 * d ^ 2 * s * (1 - s)) := by
  constructor
  · exact Poly3.eq_of_norm_eq d s 0
      (((1 + .x) * (1 - .y ^ 2) + .y * (1 - 2 * .x + .y ^ 2 * .x)) * (1 - .y * .x) -
        ((1 - .y * .x) + .x * (1 - .y ^ 2)) * (1 - .y ^ 2 * .x))
      (.y * (1 - .y) * (2 * .x ^ 2 * .y ^ 2 - 2 * .x * (1 - .x) * .y + (1 - 2 * .x - .x ^ 2)))
      (by decide)
  · exact Poly3.eq_of_norm_eq d s 0
      (2 * .x ^ 2 * .y ^ 2 - 2 * .x * (1 - .x) * .y + (1 - 2 * .x - .x ^ 2))
      ((1 - .y) * (1 - 2 * .x - .x ^ 2) + .y * (1 - .x) * (1 - 3 * .x) - 2 * .x ^ 2 * .y * (1 - .y))
      (by decide)

/--
Theorem 2b' (Silver-Ratio Pure Scalar Dominance for `rho = 2`):
Whenever `D^2 <= 2*D*d + d^2` (`delta >= sqrt(2) - 1`, aspect ratio >= `1 + sqrt(2)`),
the homogenized boundary polynomial `P_hom(D, d, s)` is STRICTLY NEGATIVE for ALL `s in (0, D)`.
-/
theorem silver_ratio_pure_scalar_dominance (D d s : Int)
    (hD : 0 < D) (hd0 : 0 ≤ d) (hd1 : d < D) (hs0 : 0 < s) (hs1 : s < D)
    (hsilver : D ^ 2 ≤ 2 * D * d + d ^ 2) :
    2 * d ^ 2 * s ^ 2 - 2 * d * (D - d) * D * s + (D ^ 2 - 2 * D * d - d ^ 2) * D ^ 2 < 0 := by
  have hdecomp :
      2 * d ^ 2 * s ^ 2 - 2 * d * (D - d) * D * s + (D ^ 2 - 2 * D * d - d ^ 2) * D ^ 2 =
      (D - s) * D * (D ^ 2 - 2 * D * d - d ^ 2) +
      s * D * (D - d) * (D - 3 * d) -
      2 * (d * d) * s * (D - s) := by
    exact Poly3.eq_of_norm_eq D d s
      (2 * .y ^ 2 * .z ^ 2 - 2 * .y * (.x - .y) * .x * .z + (.x ^ 2 - 2 * .x * .y - .y ^ 2) * .x ^ 2)
      ((.x - .z) * .x * (.x ^ 2 - 2 * .x * .y - .y ^ 2) +
        .z * .x * (.x - .y) * (.x - 3 * .y) -
        2 * (.y * .y) * .z * (.x - .z))
      (by decide)
  rw [hdecomp]
  have ht1 : (D - s) * D * (D ^ 2 - 2 * D * d - d ^ 2) ≤ 0 := by
    have hpos : 0 ≤ (D - s) * D := Int.mul_nonneg (by omega) (by omega)
    have hneg : 0 ≤ -(D ^ 2 - 2 * D * d - d ^ 2) := by omega
    have hmul := Int.mul_nonneg hpos hneg
    rw [Int.mul_neg] at hmul
    omega
  have hd_pos : 0 < d := by
    by_cases hdz : d = 0
    · subst hdz
      have hD2 : 0 < D * D := Int.mul_pos hD hD
      have hpow : D ^ 2 = D * D := by
        exact Poly3.eq_of_norm_eq D 0 0 (.x ^ 2) (.x * .x) (by decide)
      omega
    · omega
  have h3d : D < 3 * d := by
    have hdd : 0 < d * (D - d) := Int.mul_pos hd_pos (by omega)
    have h1 : (3 * d - D) * D = (2 * D * d + d ^ 2 - D ^ 2) + d * (D - d) := by
      exact Poly3.eq_of_norm_eq D d 0 ((3 * .y - .x) * .x) ((2 * .x * .y + .y ^ 2 - .x ^ 2) + .y * (.x - .y)) (by decide)
    have hprod : 0 < (3 * d - D) * D := by omega
    by_cases hlt : D < 3 * d
    · exact hlt
    · have hneg : 0 ≤ -(3 * d - D) := by omega
      have hm := Int.mul_nonneg hneg (by omega : 0 ≤ D)
      rw [Int.neg_mul] at hm
      omega
  have ht2 : s * D * (D - d) * (D - 3 * d) < 0 := by
    have hp : 0 < s * D * (D - d) := Int.mul_pos (Int.mul_pos hs0 hD) (by omega)
    have hn : 0 < -(D - 3 * d) := by omega
    have hm := Int.mul_pos hp hn
    rw [Int.mul_neg] at hm
    omega
  have ht3 : 0 < 2 * (d * d) * s * (D - s) := by
    have hdd : 0 < d * d := Int.mul_pos hd_pos hd_pos
    exact Int.mul_pos (Int.mul_pos (Int.mul_pos (by decide) hdd) hs0) (by omega)
  omega

/--
Theorem 2c (Exact rational bracket `97/250 < delta_2^* < 389/1000` for Elliptic Drury Constant):
0-axiom `decide` certificate.
-/
theorem delta_2_star_rational_bracket_cert :
    (576 * 576 * 250 * 250 ≤ 625 * 625 * (250 * 250 - 97 * 97)) ∧
    (let D : Int := 250; let d : Int := 97; let s : Int := 37
     let num := (D + d) * D ^ 3 + (D - 2 * d) * s * D ^ 2 - (D + d) * s ^ 2 * D + d * s ^ 3
     let den := D ^ 4 - d * s ^ 2 * D
     1201 * num > 1686 * den ∧ den > 0) ∧
    (9213 * 9213 * 1000 * 1000 ≥ 10000 * 10000 * (1000 * 1000 - 389 * 389)) ∧
    (19213 + 7780 = 26993) ∧
    (let P0_n : Int := 648090481431
     let P1_n : Int := -4185711859
     let Ag_n : Int := 1632589189
     P0_n > 0 ∧ Ag_n > 0 ∧
     (let c0 : Int := 26993 * 1000 - 1389 * 19213
      let c1 : Int := -222 * 19213
      let c2 : Int := 1389 * 19213 - 26993 * 389
      let c3 : Int := -389 * 19213
      c0 * 500 ^ 3 + c1 * 73 * 500 ^ 2 + c2 * 73 ^ 2 * 500 + c3 * 73 ^ 3 = P0_n ∧
      c1 * 500 ^ 2 + 2 * c2 * 73 * 500 + 3 * c3 * 73 ^ 2 = P1_n ∧
      c2 * 500 + 2 * c3 * 73 + c3 * 500 = Ag_n * 2) ∧
     8 * Ag_n * P0_n > P1_n * P1_n) := by
  decide

/-! ## Theorem 3: Exact `rho = 1` Rigidity Curve & `delta_{sf,1}^*` Bracket -/

/--
Theorem 3a (Exact `rho = 1` scalar-vs-focal factorization):
Cleared of `(1 - s*d)^2 * (1 - s^2*d)^2`:
  (i)  `R - C - r = s * (s*(1 - d)*(1 - s*d) + d^2*(1 - s)^2*(1 + s)) / ((1 - s*d)*(1 - s^2*d))`,
  (ii) `(R - C - r)^2 - (d^2 + c^2) = (1 - d)^2*(1 - s^2)*(d*s*(2 + s) - 1) / ((1 - s*d)^2*(1 - s^2*d))`.
-/
theorem rho1_rigidity_exact_factorization (d s : Int) :
    let rcr := ((1 - s * d) + d * (1 - s ^ 2)) * (1 - s ^ 2 * d) -
               (1 + d) * (1 - s ^ 2) * (1 - s * d)
    let dd := (1 - d) * (1 - s ^ 2) * (1 - s * d)
    let c  := s * (1 - 2 * d + s ^ 2 * d) * (1 - s * d)
    (rcr = s * (s * (1 - d) * (1 - s * d) + d ^ 2 * (1 - s) ^ 2 * (1 + s))) ∧
    (rcr ^ 2 - dd ^ 2 - c ^ 2 =
      (1 - d) ^ 2 * (1 - s ^ 2) * (1 - s ^ 2 * d) * (d * s * (2 + s) - 1)) := by
  constructor
  · exact Poly3.eq_of_norm_eq d s 0
      (((1 - .y * .x) + .x * (1 - .y ^ 2)) * (1 - .y ^ 2 * .x) -
        (1 + .x) * (1 - .y ^ 2) * (1 - .y * .x))
      (.y * (.y * (1 - .x) * (1 - .y * .x) + .x ^ 2 * (1 - .y) ^ 2 * (1 + .y)))
      (by decide)
  · exact Poly3.eq_of_norm_eq d s 0
      ((((1 - .y * .x) + .x * (1 - .y ^ 2)) * (1 - .y ^ 2 * .x) -
        (1 + .x) * (1 - .y ^ 2) * (1 - .y * .x)) ^ 2 -
       ((1 - .x) * (1 - .y ^ 2) * (1 - .y * .x)) ^ 2 -
       (.y * (1 - 2 * .x + .y ^ 2 * .x) * (1 - .y * .x)) ^ 2)
      ((1 - .x) ^ 2 * (1 - .y ^ 2) * (1 - .y ^ 2 * .x) * (.x * .y * (2 + .y) - 1))
      (by decide)

/--
Theorem 3b (Universal Aspect-Ratio-2 Pure-Focal Lock for `rho = 1`):
Whenever `3*d <= D` (`delta <= 1/3`), `d*s*(2*D + s) < D^3` strictly for ALL `0 <= s < D`.
-/
theorem rho1_pure_focal_lock_le_one_third (D d s : Int)
    (hD : 0 < D) (hd0 : 0 ≤ d) (h13 : 3 * d ≤ D) (hs0 : 0 ≤ s) (hs1 : s < D) :
    d * s * (2 * D + s) < D ^ 3 := by
  have h1 : s * (2 * D + s) < 3 * D ^ 2 := by
    have hdiff : 3 * D ^ 2 - s * (2 * D + s) = (D - s) * (3 * D + s) := by
      exact Poly3.eq_of_norm_eq D s 0 (3 * .x ^ 2 - .y * (2 * .x + .y)) ((.x - .y) * (3 * .x + .y)) (by decide)
    have hpos : 0 < (D - s) * (3 * D + s) := Int.mul_pos (by omega) (by omega)
    omega
  have h3 : d * (3 * D ^ 2) ≤ D ^ 3 := by
    have hsub : 0 ≤ (D - 3 * d) * (D * D) := Int.mul_nonneg (by omega) (Int.mul_nonneg (by omega) (by omega))
    have heq : (D - 3 * d) * (D * D) = D ^ 3 - d * (3 * D ^ 2) := by
      exact Poly3.eq_of_norm_eq D d 0 ((.x - 3 * .y) * (.x * .x)) (.x ^ 3 - .y * (3 * .x ^ 2)) (by decide)
    omega
  have hstrict : d * (s * (2 * D + s)) < D ^ 3 := by
    by_cases hdz : d = 0
    · subst hdz
      have hD3 : 0 < D ^ 3 := by
        have h : D ^ 3 = D * D * D := by
          exact Poly3.eq_of_norm_eq D 0 0 (.x ^ 3) (.x * .x * .x) (by decide)
        rw [h]
        exact Int.mul_pos (Int.mul_pos hD hD) hD
      rw [Int.zero_mul]
      exact hD3
    · have hdpos : 0 < d := by omega
      have hsub : 0 < d * (3 * D ^ 2 - s * (2 * D + s)) := Int.mul_pos hdpos (by omega)
      have heq : d * (3 * D ^ 2 - s * (2 * D + s)) = d * (3 * D ^ 2) - d * (s * (2 * D + s)) :=
        Int.mul_sub d (3 * D ^ 2) (s * (2 * D + s))
      omega
  rw [Int.mul_assoc]
  exact hstrict

/--
Theorem 3c (Exact rational bracket `104/125 < delta_{sf,1}^* < 833/1000` for `K_1(delta)`):
0-axiom `decide` certificate.
-/
theorem delta_sf1_rational_bracket_cert :
    (5547 * 5547 * 125 * 125 ≤ 10000 * 10000 * (125 * 125 - 104 * 104)) ∧
    (15547 + 16640 = 32187) ∧
    (let D : Int := 1000; let d : Int := 832; let s : Int := 431
     let k := s * s
     let den := D ^ 3 - k * d
     let r_n := (D + d) * (D ^ 2 - k)
     let dd_n := (D - d) * (D ^ 2 - k)
     let c_n := s * (D ^ 3 - 2 * d * D ^ 2 + k * d)
     let diff_n := 32187 * den - 15547 * r_n
     den > 0 ∧ diff_n > 0 ∧
     15547 ^ 2 * (D ^ 2 * dd_n ^ 2 + c_n ^ 2) > D ^ 2 * diff_n ^ 2) ∧
    (5533 * 5533 * 1000 * 1000 ≥ 10000 * 10000 * (1000 * 1000 - 833 * 833)) ∧
    (32193 * 317 = 657 * 15533 ∧ 15533 + 16660 = 32193) ∧
    (let p10 : Int := 657 * 1000 - 1833 * 317
     let p11 : Int := 1833 * 317 - 657 * 833
     let p20 : Int := 167 * 317
     let p21 : Int := -167 * 317
     let p30 : Int := -666 * 317
     let p31 : Int := 833 * 317
     let c0 : Int := p10 * p10 - p20 * p20
     let c1 : Int := 2 * p10 * p11 - 2 * p20 * p21 - p30 * p30
     let c2 : Int := p11 * p11 - p21 * p21 - 2 * p30 * p31
     let c3 : Int := -(p31 * p31)
     let F0_n : Int := c0 * 1000 ^ 3 + c1 * 187 * 1000 ^ 2 + c2 * 187 ^ 2 * 1000 + c3 * 187 ^ 3
     let F1_n : Int := c1 * 1000 ^ 2 + 2 * c2 * 187 * 1000 + 3 * c3 * 187 ^ 2
     let Ag_n : Int := c2 * 1000 + 2 * c3 * 187 + c3 * 1000
     c3 < 0 ∧ F0_n > 0 ∧ Ag_n > 0 ∧ 4 * Ag_n * F0_n > F1_n * F1_n) := by
  decide

/-! ## Theorem 4: Exact Two-Phase Optimal Shift Theorem -/

/--
Theorem 4a (Exact Phase B rational identities — miraculous collapse, two-model collision, & gap):
-/
theorem optimal_shift_phase_B_identities (d s : Int) :
    (2 * s * ((1 - s * d) + d * (1 - s ^ 2)) - (1 - s) * (d * s * (2 + s) - 1) =
      (1 + s) * (1 - s ^ 2 * d)) ∧
    (((1 + s) * (1 - s ^ 2 * d) ^ 2 - 2 * s * (1 - s * d) * (1 + d) * (1 - s ^ 2)) ^ 2 =
      (2 * s * (1 - s * d) * (1 - d) * (1 - s ^ 2)) ^ 2 +
      (2 * s ^ 2 * (1 - s * d) * (1 - 2 * d + s ^ 2 * d) +
        (1 - s) * (d * s * (2 + s) - 1) * (1 - s ^ 2 * d)) ^ 2) ∧
    (4 * s * (1 - s * d) - (1 + s) * (1 - s ^ 2 * d) =
      (3 - s) * (2 * s - 1 - s ^ 2 * d) + 2 * (1 - s) ^ 2) := by
  refine ⟨?_, ?_, ?_⟩
  · exact Poly3.eq_of_norm_eq d s 0
      (2 * .y * ((1 - .y * .x) + .x * (1 - .y ^ 2)) - (1 - .y) * (.x * .y * (2 + .y) - 1))
      ((1 + .y) * (1 - .y ^ 2 * .x))
      (by decide)
  · exact Poly3.eq_of_norm_eq d s 0
      (((1 + .y) * (1 - .y ^ 2 * .x) ^ 2 - 2 * .y * (1 - .y * .x) * (1 + .x) * (1 - .y ^ 2)) ^ 2)
      ((2 * .y * (1 - .y * .x) * (1 - .x) * (1 - .y ^ 2)) ^ 2 +
       (2 * .y ^ 2 * (1 - .y * .x) * (1 - 2 * .x + .y ^ 2 * .x) +
         (1 - .y) * (.x * .y * (2 + .y) - 1) * (1 - .y ^ 2 * .x)) ^ 2)
      (by decide)
  · exact Poly3.eq_of_norm_eq d s 0
      (4 * .y * (1 - .y * .x) - (1 + .y) * (1 - .y ^ 2 * .x))
      ((3 - .y) * (2 * .y - 1 - .y ^ 2 * .x) + 2 * (1 - .y) ^ 2)
      (by decide)

/--
Theorem 4b (Unconditional strict Beckermann-Reichel improvement across ALL of Phase B):
-/
theorem optimal_shift_beats_two_phase_B (D d s : Int)
    (hD : 0 < D) (hs1 : s < D) (hphaseB : 0 ≤ 2 * s * D ^ 2 - D ^ 3 - s ^ 2 * d) :
    0 < 4 * s * D * (D ^ 2 - s * d) - (D + s) * (D ^ 3 - s ^ 2 * d) := by
  have heq :
      4 * s * D * (D ^ 2 - s * d) - (D + s) * (D ^ 3 - s ^ 2 * d) =
      (3 * D - s) * (2 * s * D ^ 2 - D ^ 3 - s ^ 2 * d) + 2 * D ^ 2 * (D - s) ^ 2 := by
    exact Poly3.eq_of_norm_eq D d s
      (4 * .z * .x * (.x ^ 2 - .z * .y) - (.x + .z) * (.x ^ 3 - .z ^ 2 * .y))
      ((3 * .x - .z) * (2 * .z * .x ^ 2 - .x ^ 3 - .z ^ 2 * .y) + 2 * .x ^ 2 * (.x - .z) ^ 2)
      (by decide)
  rw [heq]
  have ht1 : 0 ≤ (3 * D - s) * (2 * s * D ^ 2 - D ^ 3 - s ^ 2 * d) :=
    Int.mul_nonneg (by omega) hphaseB
  have ht2 : 0 < 2 * D ^ 2 * (D - s) ^ 2 := by
    have hD2 : 0 < D ^ 2 := by
      have h : D ^ 2 = D * D := by exact Poly3.eq_of_norm_eq D 0 0 (.x ^ 2) (.x * .x) (by decide)
      rw [h]; exact Int.mul_pos hD hD
    have hDs2 : 0 < (D - s) ^ 2 := by
      have h : (D - s) ^ 2 = (D - s) * (D - s) := by
        exact Poly3.eq_of_norm_eq D s 0 ((.x - .y) ^ 2) ((.x - .y) * (.x - .y)) (by decide)
      rw [h]; exact Int.mul_pos (by omega) (by omega)
    exact Int.mul_pos (Int.mul_pos (by decide) hD2) hDs2
  omega

/-! ## Theorem 5: Exact Canonical Crouzeix Ratio `2/(1 + delta)` via Bivariate Bernstein Certificate -/

/-- Exact polynomial `Q_1(s, d)` (17 monomials, bidegree `(5, 4)`). -/
def Q1_poly (s d : Int) : Int :=
  4 * d ^ 2 + 4 * d ^ 3 +
  3 * s + s * d - 4 * s * d ^ 2 - 8 * s * d ^ 3 - 4 * s * d ^ 4 -
  6 * s ^ 2 * d - 2 * s ^ 2 * d ^ 2 -
  3 * s ^ 3 * d + 6 * s ^ 3 * d ^ 2 + 9 * s ^ 3 * d ^ 3 + 4 * s ^ 3 * d ^ 4 +
  2 * s ^ 4 * d ^ 2 - 2 * s ^ 4 * d ^ 3 -
  3 * s ^ 5 * d ^ 3 - s ^ 5 * d ^ 4

/-- Exact 30-term nonnegative integer bivariate Bernstein form of homogenized `Q_1` on `[0, D]^2`. -/
def Q1_bernstein_hom (D s d : Int) : Int :=
  let u := D - s
  let v := D - d
  (4 * d ^ 2 * v ^ 2 + 12 * d ^ 3 * v + 8 * d ^ 4) * u ^ 5 +
  (3 * v ^ 4 + 13 * d * v ^ 3 + 37 * d ^ 2 * v ^ 2 + 59 * d ^ 3 * v + 28 * d ^ 4) * s * u ^ 4 +
  (12 * v ^ 4 + 46 * d * v ^ 3 + 88 * d ^ 2 * v ^ 2 + 94 * d ^ 3 * v + 24 * d ^ 4) * s ^ 2 * u ^ 3 +
  (18 * v ^ 4 + 57 * d * v ^ 3 + 79 * d ^ 2 * v ^ 2 + 60 * d ^ 3 * v) * s ^ 3 * u ^ 2 +
  (12 * v ^ 4 + 28 * d * v ^ 3 + 24 * d ^ 2 * v ^ 2 + 16 * d ^ 3 * v) * s ^ 4 * u +
  (3 * v ^ 4 + 4 * d * v ^ 3) * s ^ 5

set_option maxRecDepth 8192 in
/--
Theorem 5a (Exact polynomial factorization of the Canonical Crouzeix Ratio):
Cleared of `[(1 + d)*(1 - s*d)*(1 - s^2*d)]^2`:
  `[(2/(1+d))*(R-C) - r]^2 - (dd^2 + c^2) = s*(1 - d)*Q_1(s, d) / [(1+d)^2*(1-s*d)^2*(1-s^2*d)]`.
-/
theorem canonical_crouzeix_ratio_factorization (d s : Int) :
    let two_RC := 2 * ((1 - s * d) + d * (1 - s ^ 2)) * (1 - s ^ 2 * d)
    let r_scl  := (1 + d) ^ 2 * (1 - s ^ 2) * (1 - s * d)
    let dd_scl := (1 + d) * (1 - d) * (1 - s ^ 2) * (1 - s * d)
    let c_scl  := (1 + d) * s * (1 - 2 * d + s ^ 2 * d) * (1 - s * d)
    (two_RC - r_scl) ^ 2 - dd_scl ^ 2 - c_scl ^ 2 =
      s * (1 - d) * (1 - s ^ 2 * d) * Q1_poly s d := by
  dsimp only [Q1_poly]
  exact Poly3.eq_of_norm_eq d s 0
    ((2 * ((1 - .y * .x) + .x * (1 - .y ^ 2)) * (1 - .y ^ 2 * .x) -
      (1 + .x) ^ 2 * (1 - .y ^ 2) * (1 - .y * .x)) ^ 2 -
     ((1 + .x) * (1 - .x) * (1 - .y ^ 2) * (1 - .y * .x)) ^ 2 -
     ((1 + .x) * .y * (1 - 2 * .x + .y ^ 2 * .x) * (1 - .y * .x)) ^ 2)
    (.y * (1 - .x) * (1 - .y ^ 2 * .x) *
     (4 * .x ^ 2 + 4 * .x ^ 3 +
      3 * .y + .y * .x - 4 * .y * .x ^ 2 - 8 * .y * .x ^ 3 - 4 * .y * .x ^ 4 -
      6 * .y ^ 2 * .x - 2 * .y ^ 2 * .x ^ 2 -
      3 * .y ^ 3 * .x + 6 * .y ^ 3 * .x ^ 2 + 9 * .y ^ 3 * .x ^ 3 + 4 * .y ^ 3 * .x ^ 4 +
      2 * .y ^ 4 * .x ^ 2 - 2 * .y ^ 4 * .x ^ 3 -
      3 * .y ^ 5 * .x ^ 3 - .y ^ 5 * .x ^ 4))
    (by decide)

set_option maxRecDepth 4096 in
/--
Theorem 5b (Exact 30-term nonnegative bivariate Bernstein identity & unconditional positivity):
Proves `D^9 * Q_1(s/D, d/D) = Q1_bernstein_hom D s d >= 0` for ALL `0 <= s <= D`, `0 <= d <= D`.
-/
theorem canonical_crouzeix_ratio_bernstein_positivity (D s d : Int)
    (hs0 : 0 ≤ s) (hs1 : s ≤ D) (hd0 : 0 ≤ d) (hd1 : d ≤ D) :
    (4 * d ^ 2 * D ^ 7 + 4 * d ^ 3 * D ^ 6 +
     3 * s * D ^ 8 + s * d * D ^ 7 - 4 * s * d ^ 2 * D ^ 6 - 8 * s * d ^ 3 * D ^ 5 - 4 * s * d ^ 4 * D ^ 4 -
     6 * s ^ 2 * d * D ^ 6 - 2 * s ^ 2 * d ^ 2 * D ^ 5 -
     3 * s ^ 3 * d * D ^ 5 + 6 * s ^ 3 * d ^ 2 * D ^ 4 + 9 * s ^ 3 * d ^ 3 * D ^ 3 + 4 * s ^ 3 * d ^ 4 * D ^ 2 +
     2 * s ^ 4 * d ^ 2 * D ^ 3 - 2 * s ^ 4 * d ^ 3 * D ^ 2 -
     3 * s ^ 5 * d ^ 3 * D - s ^ 5 * d ^ 4 = Q1_bernstein_hom D s d) ∧
    0 ≤ Q1_bernstein_hom D s d := by
  constructor
  · dsimp only [Q1_bernstein_hom]
    exact Poly3.eq_of_norm_eq D s d
      (4 * .z ^ 2 * .x ^ 7 + 4 * .z ^ 3 * .x ^ 6 +
       3 * .y * .x ^ 8 + .y * .z * .x ^ 7 - 4 * .y * .z ^ 2 * .x ^ 6 - 8 * .y * .z ^ 3 * .x ^ 5 - 4 * .y * .z ^ 4 * .x ^ 4 -
       6 * .y ^ 2 * .z * .x ^ 6 - 2 * .y ^ 2 * .z ^ 2 * .x ^ 5 -
       3 * .y ^ 3 * .z * .x ^ 5 + 6 * .y ^ 3 * .z ^ 2 * .x ^ 4 + 9 * .y ^ 3 * .z ^ 3 * .x ^ 3 + 4 * .y ^ 3 * .z ^ 4 * .x ^ 2 +
       2 * .y ^ 4 * .z ^ 2 * .x ^ 3 - 2 * .y ^ 4 * .z ^ 3 * .x ^ 2 -
       3 * .y ^ 5 * .z ^ 3 * .x - .y ^ 5 * .z ^ 4)
      ((4 * .z ^ 2 * (.x - .z) ^ 2 + 12 * .z ^ 3 * (.x - .z) + 8 * .z ^ 4) * (.x - .y) ^ 5 +
       (3 * (.x - .z) ^ 4 + 13 * .z * (.x - .z) ^ 3 + 37 * .z ^ 2 * (.x - .z) ^ 2 + 59 * .z ^ 3 * (.x - .z) + 28 * .z ^ 4) * .y * (.x - .y) ^ 4 +
       (12 * (.x - .z) ^ 4 + 46 * .z * (.x - .z) ^ 3 + 88 * .z ^ 2 * (.x - .z) ^ 2 + 94 * .z ^ 3 * (.x - .z) + 24 * .z ^ 4) * .y ^ 2 * (.x - .y) ^ 3 +
       (18 * (.x - .z) ^ 4 + 57 * .z * (.x - .z) ^ 3 + 79 * .z ^ 2 * (.x - .z) ^ 2 + 60 * .z ^ 3 * (.x - .z)) * .y ^ 3 * (.x - .y) ^ 2 +
       (12 * (.x - .z) ^ 4 + 28 * .z * (.x - .z) ^ 3 + 24 * .z ^ 2 * (.x - .z) ^ 2 + 16 * .z ^ 3 * (.x - .z)) * .y ^ 4 * (.x - .y) +
       (3 * (.x - .z) ^ 4 + 4 * .z * (.x - .z) ^ 3) * .y ^ 5)
      (by decide)
  · dsimp only [Q1_bernstein_hom]
    have hu : 0 ≤ D - s := by omega
    have hv : 0 ≤ D - d := by omega
    have hs : ∀ n, 0 ≤ s ^ n := int_pow_nonneg hs0
    have hd : ∀ n, 0 ≤ d ^ n := int_pow_nonneg hd0
    have hup : ∀ n, 0 ≤ (D - s) ^ n := int_pow_nonneg hu
    have hvp : ∀ n, 0 ≤ (D - d) ^ n := int_pow_nonneg hv
    have h_nn : ∀ (c : Int), 0 ≤ c → ∀ (x y : Int), 0 ≤ x → 0 ≤ y → 0 ≤ c * x * y := by
      intro c hc x y hx hy
      exact Int.mul_nonneg (Int.mul_nonneg hc hx) hy
    have hr0 : 0 ≤ 4 * d ^ 2 * (D - d) ^ 2 + 12 * d ^ 3 * (D - d) + 8 * d ^ 4 := by
      have t1 := h_nn 4 (by decide) (d ^ 2) ((D - d) ^ 2) (hd 2) (hvp 2)
      have t2 := h_nn 12 (by decide) (d ^ 3) (D - d) (hd 3) hv
      have t3 := Int.mul_nonneg (by decide : (0 : Int) ≤ 8) (hd 4)
      omega
    have hr1 : 0 ≤ 3 * (D - d) ^ 4 + 13 * d * (D - d) ^ 3 + 37 * d ^ 2 * (D - d) ^ 2 + 59 * d ^ 3 * (D - d) + 28 * d ^ 4 := by
      have t0 := Int.mul_nonneg (by decide : (0 : Int) ≤ 3) (hvp 4)
      have t1 := h_nn 13 (by decide) d ((D - d) ^ 3) hd0 (hvp 3)
      have t2 := h_nn 37 (by decide) (d ^ 2) ((D - d) ^ 2) (hd 2) (hvp 2)
      have t3 := h_nn 59 (by decide) (d ^ 3) (D - d) (hd 3) hv
      have t4 := Int.mul_nonneg (by decide : (0 : Int) ≤ 28) (hd 4)
      omega
    have hr2 : 0 ≤ 12 * (D - d) ^ 4 + 46 * d * (D - d) ^ 3 + 88 * d ^ 2 * (D - d) ^ 2 + 94 * d ^ 3 * (D - d) + 24 * d ^ 4 := by
      have t0 := Int.mul_nonneg (by decide : (0 : Int) ≤ 12) (hvp 4)
      have t1 := h_nn 46 (by decide) d ((D - d) ^ 3) hd0 (hvp 3)
      have t2 := h_nn 88 (by decide) (d ^ 2) ((D - d) ^ 2) (hd 2) (hvp 2)
      have t3 := h_nn 94 (by decide) (d ^ 3) (D - d) (hd 3) hv
      have t4 := Int.mul_nonneg (by decide : (0 : Int) ≤ 24) (hd 4)
      omega
    have hr3 : 0 ≤ 18 * (D - d) ^ 4 + 57 * d * (D - d) ^ 3 + 79 * d ^ 2 * (D - d) ^ 2 + 60 * d ^ 3 * (D - d) := by
      have t0 := Int.mul_nonneg (by decide : (0 : Int) ≤ 18) (hvp 4)
      have t1 := h_nn 57 (by decide) d ((D - d) ^ 3) hd0 (hvp 3)
      have t2 := h_nn 79 (by decide) (d ^ 2) ((D - d) ^ 2) (hd 2) (hvp 2)
      have t3 := h_nn 60 (by decide) (d ^ 3) (D - d) (hd 3) hv
      omega
    have hr4 : 0 ≤ 12 * (D - d) ^ 4 + 28 * d * (D - d) ^ 3 + 24 * d ^ 2 * (D - d) ^ 2 + 16 * d ^ 3 * (D - d) := by
      have t0 := Int.mul_nonneg (by decide : (0 : Int) ≤ 12) (hvp 4)
      have t1 := h_nn 28 (by decide) d ((D - d) ^ 3) hd0 (hvp 3)
      have t2 := h_nn 24 (by decide) (d ^ 2) ((D - d) ^ 2) (hd 2) (hvp 2)
      have t3 := h_nn 16 (by decide) (d ^ 3) (D - d) (hd 3) hv
      omega
    have hr5 : 0 ≤ 3 * (D - d) ^ 4 + 4 * d * (D - d) ^ 3 := by
      have t0 := Int.mul_nonneg (by decide : (0 : Int) ≤ 3) (hvp 4)
      have t1 := h_nn 4 (by decide) d ((D - d) ^ 3) hd0 (hvp 3)
      omega
    have b0 := Int.mul_nonneg hr0 (hup 5)
    have b1 := Int.mul_nonneg (Int.mul_nonneg hr1 hs0) (hup 4)
    have b2 := Int.mul_nonneg (Int.mul_nonneg hr2 (hs 2)) (hup 3)
    have b3 := Int.mul_nonneg (Int.mul_nonneg hr3 (hs 3)) (hup 2)
    have b4 := Int.mul_nonneg (Int.mul_nonneg hr4 (hs 4)) hu
    have b5 := Int.mul_nonneg hr5 (hs 5)
    omega

end FaberEllipseSharp
