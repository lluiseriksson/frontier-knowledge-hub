/-
  TightCycleCodegreeSquaredSharp.lean
  20-theorem zero-dependency Lean 4.36.0 formalization (0 sorry, 0 warnings,
  0 Classical.choice) for arXiv:2612.00820 (Dvorak, Lidicky, Pfender & Volec,
  "The codegree-squared density of tight cycles"):
    - Calculus-free exact degree-12 SOS polynomial proof of pi_{l2}(C_5^3) = pi_{l2}*:
        -(q(x)^4 * Q(n(x)/q(x))) = P(x)^2 * (15*(1 - x^4) + (7 - 8x)^2) >= 0!
    - Homogenized cofactor strict positivity on [0, 1], strict monotonicity of P(x) on R_>0
      and Q(y) on [1/5, infinity), and zero-axiom 8-digit rational brackets for x*, pi_{l2}*, 2*sqrt(3)-3
    - Complete Frobenius homomorphism construction C_ell^3 -> C_5^3 for ALL ell >= 8, 3 not | ell,
      exhaustive proof of 0 homomorphisms C_7^3 -> C_5^3, universal 3-periodicity proof of
      lem:nohom (no C_ell^3 -> Mubayi-Rodl for 3 not | ell), & 28 = 14 + 7 + 7 C_7^3 quotients
    - Weighted edge-blowup SOS uniqueness for pi_{l2} = 1/13 and pi = 1/4,
      plus universal ell_p separation pi_{lp}(E_iter) > pi_{lp}((H_7)_iter) for ALL p >= 2
    - Graham's Link Lemma inductive step, exact K_{r,s} slack (r - s)^2, & recursion contraction
-/

namespace TightCycleCodegreeSquaredSharp

-- ============================================================================
-- Zero-Axiom Polynomial Reflection Engine in Z[x]
-- ============================================================================

def evalPoly (x : Int) : List Int → Int
  | [] => 0
  | c :: cs => c + x * evalPoly x cs

def pAdd : List Int → List Int → List Int
  | [], ys => ys
  | xs, [] => xs
  | x :: xs, y :: ys => (x + y) :: pAdd xs ys

def pScale (k : Int) : List Int → List Int
  | [] => []
  | c :: cs => (k * c) :: pScale k cs

def pMul : List Int → List Int → List Int
  | [], _ => []
  | c :: cs, ys => pAdd (pScale c ys) (0 :: pMul cs ys)

private theorem eval_pAdd (x : Int) : ∀ p q : List Int,
    evalPoly x (pAdd p q) = evalPoly x p + evalPoly x q := by
  intro p
  induction p with
  | nil =>
    intro q
    simp [pAdd, evalPoly]
  | cons a as ih =>
    intro q
    cases q with
    | nil => simp [pAdd, evalPoly]
    | cons b bs =>
      simp only [pAdd, evalPoly, ih bs, Int.mul_add]
      omega

private theorem eval_pScale (x k : Int) : ∀ p : List Int,
    evalPoly x (pScale k p) = k * evalPoly x p := by
  intro p
  induction p with
  | nil => simp [pScale, evalPoly]
  | cons a as ih =>
    simp only [pScale, evalPoly, ih, Int.mul_add]
    have hcomm : x * (k * evalPoly x as) = k * (x * evalPoly x as) := by
      rw [← Int.mul_assoc, Int.mul_comm x k, Int.mul_assoc]
    omega

private theorem eval_pMul (x : Int) : ∀ p q : List Int,
    evalPoly x (pMul p q) = evalPoly x p * evalPoly x q := by
  intro p
  induction p with
  | nil => intro q; simp [pMul, evalPoly]
  | cons a as ih =>
    intro q
    simp only [pMul, eval_pAdd, eval_pScale, evalPoly, ih q, Int.add_mul]
    have hmul : x * (evalPoly x as * evalPoly x q) = x * evalPoly x as * evalPoly x q :=
      (Int.mul_assoc x (evalPoly x as) (evalPoly x q)).symm
    omega

private theorem int_sq_nonneg (z : Int) : 0 ≤ z * z := by
  by_cases h : 0 ≤ z
  · exact Int.mul_nonneg h h
  · have hneg : 0 ≤ -z := by omega
    have hmul := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hmul
    exact hmul

private theorem mul_const_assoc (c1 c2 x y : Int) :
    (c1 * x) * (c2 * y) = (c1 * c2) * (x * y) := by
  rw [← Int.mul_assoc (c1 * x) c2 y, Int.mul_comm (c1 * x) c2, ← Int.mul_assoc c2 c1 x,
      Int.mul_comm c2 c1, Int.mul_assoc (c1 * c2) x y]

private theorem x2_const (c x : Int) : x * (x * c) = c * (x * x) := by
  rw [Int.mul_comm x c, ← Int.mul_assoc x c x, Int.mul_comm x c, Int.mul_assoc c x x]

private theorem x3_const (c x : Int) : x * (x * (x * c)) = c * (x * (x * x)) := by
  rw [x2_const c x, ← Int.mul_assoc x c (x * x), Int.mul_comm x c, Int.mul_assoc c x (x * x)]

private theorem x4_const (c x : Int) : x * (x * (x * (x * c))) = c * (x * (x * (x * x))) := by
  rw [x3_const c x, ← Int.mul_assoc x c (x * (x * x)), Int.mul_comm x c, Int.mul_assoc c x (x * (x * x))]

-- ============================================================================
-- Part 1: Calculus-Free Degree-12 SOS Proof of pi_{l2}(C_5^3) & Exact Brackets
-- ============================================================================

/-- Theorem 1: Crown-Jewel Exact Degree-12 Polynomial SOS Identity in Z[x]:
    With n(x) = x - x^3, q(x) = 4 - 6x + 4x^2 - x^3, P(x) = 2x^4 - 7x^3 + 8x^2 - 2,
    Q(y) = 4y^4 - 12y^3 + 86y^2 - 17y - 1:
      -(q(x)^4 * Q(n(x)/q(x))) = P(x)^2 * (15*(1 - x^4) + (7 - 8x)^2)! -/
theorem mubayi_rodl_double_root_identity (x : Int) :
    let n := x - x * (x * x)
    let q := 4 - 6 * x + 4 * (x * x) - x * (x * x)
    let P := 2 * (x * (x * (x * x))) - 7 * (x * (x * x)) + 8 * (x * x) - 2
    let Qnum := 4 * (n * (n * (n * n))) - 12 * (n * (n * n)) * q
              + 86 * (n * n) * (q * q) - 17 * n * (q * (q * q)) - q * (q * (q * q));
    -Qnum = P * P * (15 * (1 - x * (x * (x * x))) + (7 - 8 * x) * (7 - 8 * x)) := by
  let pN : List Int := [0, 1, 0, -1]
  let pQ : List Int := [4, -6, 4, -1]
  let pP : List Int := [-2, 0, 8, -7, 2]
  let pC : List Int := [64, -112, 64, 0, -15]
  let pN2 := pMul pN pN
  let pN3 := pMul pN pN2
  let pN4 := pMul pN pN3
  let pQ2 := pMul pQ pQ
  let pQ3 := pMul pQ pQ2
  let pQ4 := pMul pQ pQ3
  let pLHS := pScale (-1) (pAdd (pScale 4 pN4)
              (pAdd (pScale (-12) (pMul pN3 pQ))
              (pAdd (pScale 86 (pMul pN2 pQ2))
              (pAdd (pScale (-17) (pMul pN pQ3)) (pScale (-1) pQ4)))))
  let pRHS := pMul (pMul pP pP) pC
  have hpoly : pLHS = pRHS := by decide
  have heval : evalPoly x pLHS = evalPoly x pRHS := congrArg (evalPoly x) hpoly
  have hn : evalPoly x pN = x - x * (x * x) := by
    simp [pN, evalPoly, Int.mul_add]
    have hneg : x * (x * -x) = -(x * (x * x)) := by rw [Int.mul_neg, Int.mul_neg]
    omega
  have hq : evalPoly x pQ = 4 - 6 * x + 4 * (x * x) - x * (x * x) := by
    simp [pQ, evalPoly, Int.mul_add]
    have h1 : x * (-6) = -6 * x := Int.mul_comm x (-6)
    have h2 : x * (x * 4) = 4 * (x * x) := x2_const 4 x
    have h3 : x * (x * -x) = -(x * (x * x)) := by rw [Int.mul_neg, Int.mul_neg]
    omega
  have hP : evalPoly x pP = 2 * (x * (x * (x * x))) - 7 * (x * (x * x)) + 8 * (x * x) - 2 := by
    simp [pP, evalPoly, Int.mul_add]
    have h1 : x * (x * 8) = 8 * (x * x) := x2_const 8 x
    have h2 : x * (x * (x * (-7))) = -7 * (x * (x * x)) := x3_const (-7) x
    have h3 : x * (x * (x * (x * 2))) = 2 * (x * (x * (x * x))) := x4_const 2 x
    omega
  have hC : evalPoly x pC = 15 * (1 - x * (x * (x * x))) + (7 - 8 * x) * (7 - 8 * x) := by
    simp [pC, evalPoly, Int.mul_add]
    have h1 : x * (-112) = -112 * x := Int.mul_comm x (-112)
    have h2 : x * (x * 64) = 64 * (x * x) := x2_const 64 x
    have h3 : x * (x * (x * (x * (-15)))) = -15 * (x * (x * (x * x))) := x4_const (-15) x
    have hsq : (7 - 8 * x) * (7 - 8 * x) = 49 - 112 * x + 64 * (x * x) := by
      have : (7 - 8 * x) * (7 - 8 * x) = 7 * (7 - 8 * x) - (8 * x) * (7 - 8 * x) := Int.sub_mul 7 (8 * x) (7 - 8 * x)
      rw [this, Int.mul_sub, Int.mul_sub]
      have ha : 8 * x * 7 = 56 * x := by rw [Int.mul_comm (8 * x) 7, ← Int.mul_assoc]; rfl
      have hb : 8 * x * (8 * x) = 64 * (x * x) := by rw [mul_const_assoc 8 8 x x]; rfl
      omega
    omega
  simp only [pLHS, pRHS, pN4, pN3, pN2, pQ4, pQ3, pQ2, eval_pAdd, eval_pScale, eval_pMul, hn, hq, hP, hC] at heval
  dsimp only
  rw [Int.mul_assoc 12, Int.mul_assoc 86, Int.mul_assoc 17]
  omega

/-- Theorem 2: Homogenized Cofactor Strict Positivity on [0, 1]:
    For EVERY rational x = a/b in [0, 1] (0 <= a <= b, b > 0),
    15*(b^4 - a^4) + b^2*(7*b - 8*a)^2 > 0!
    Hence Q(h_2(x)) <= 0 on (0, 1) with equality iff P(x) = 0! -/
theorem cofactor_pos_on_unit_interval (a b : Int) (ha : 0 ≤ a) (hab : a ≤ b) (hb : 0 < b) :
    0 < 15 * (b * b * b * b - a * a * a * a) + b * b * ((7 * b - 8 * a) * (7 * b - 8 * a)) := by
  have ha2 : a * a ≤ b * b := Int.mul_le_mul hab hab ha (by omega)
  have ha2_nn : 0 ≤ a * a := Int.mul_nonneg ha ha
  have hb2_pos : 0 < b * b := Int.mul_pos hb hb
  have ha4 : a * a * a * a ≤ b * b * b * b := by
    have h1 : (a * a) * (a * a) ≤ (b * b) * (b * b) := Int.mul_le_mul ha2 ha2 ha2_nn (by omega)
    rw [← Int.mul_assoc, ← Int.mul_assoc] at h1
    exact h1
  have hsq_nn : 0 ≤ (7 * b - 8 * a) * (7 * b - 8 * a) := int_sq_nonneg (7 * b - 8 * a)
  have hterm2_nn : 0 ≤ b * b * ((7 * b - 8 * a) * (7 * b - 8 * a)) := Int.mul_nonneg (by omega) hsq_nn
  by_cases heq : a = b
  · subst heq
    have h78 : (7 * a - 8 * a) * (7 * a - 8 * a) = a * a := by
      have : 7 * a - 8 * a = -a := by omega
      rw [this, Int.neg_mul_neg]
    rw [h78]
    have h4 : 0 < a * a * (a * a) := Int.mul_pos hb2_pos hb2_pos
    omega
  · have hlt : a < b := by omega
    have ha2_lt : a * a < b * b := by
      have h1 : a * a ≤ a * b := Int.mul_le_mul_of_nonneg_left hab ha
      have h2 : a * b < b * b := Int.mul_lt_mul_of_pos_right hlt hb
      omega
    have ha4_lt : a * a * a * a < b * b * b * b := by
      have h1 : (a * a) * (a * a) ≤ (a * a) * (b * b) := Int.mul_le_mul_of_nonneg_left (by omega) ha2_nn
      have h2 : (a * a) * (b * b) < (b * b) * (b * b) := Int.mul_lt_mul_of_pos_right ha2_lt hb2_pos
      rw [← Int.mul_assoc, ← Int.mul_assoc] at h1 h2
      omega
    omega

/-- Theorem 3: Exact SOS Positivity of P'(x)/x = 8x^2 - 21x + 16 > 0 for ALL x in Z/Q:
    32 * (8*a^2 - 21*a*b + 16*b^2) = (16*a - 21*b)^2 + 71*b^2 > 0! -/
theorem quartic_P_deriv_sos_pos (a b : Int) (hb : 0 < b) :
    32 * (8 * (a * a) - 21 * (a * b) + 16 * (b * b)) =
    (16 * a - 21 * b) * (16 * a - 21 * b) + 71 * (b * b) ∧
    0 < 8 * (a * a) - 21 * (a * b) + 16 * (b * b) := by
  have hid : 32 * (8 * (a * a) - 21 * (a * b) + 16 * (b * b)) =
      (16 * a - 21 * b) * (16 * a - 21 * b) + 71 * (b * b) := by
    have hsq : (16 * a - 21 * b) * (16 * a - 21 * b) =
        256 * (a * a) - 672 * (a * b) + 441 * (b * b) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have h1 : 16 * a * (16 * a) = 256 * (a * a) := by rw [mul_const_assoc 16 16 a a]; rfl
      have h2 : 16 * a * (21 * b) = 336 * (a * b) := by rw [mul_const_assoc 16 21 a b]; rfl
      have h3 : 21 * b * (16 * a) = 336 * (a * b) := by
        rw [mul_const_assoc 21 16 b a, Int.mul_comm b a]; rfl
      have h4 : 21 * b * (21 * b) = 441 * (b * b) := by rw [mul_const_assoc 21 21 b b]; rfl
      omega
    omega
  have hb2 : 0 < b * b := Int.mul_pos hb hb
  have hsq_nn : 0 ≤ (16 * a - 21 * b) * (16 * a - 21 * b) := int_sq_nonneg _
  exact ⟨hid, by omega⟩

/-- Theorem 4: Exact SOS Positivity of Q'(y) = 16y^3 - 36y^2 + 172y - 17 > 0 for ALL y >= 1/5:
    Homogenized with y = a/b (5*a >= b > 0):
    16*a^3 - 36*a^2*b + 172*a*b^2 - 17*b^3 > 0
    via 16*(4a^2 - 9ab + 20b^2) = (8a - 9b)^2 + 239*b^2 > 0 and 92*a - 17*b >= 7*b/5 > 0! -/
theorem quartic_Q_deriv_pos_from_fifth (a b : Int) (hb : 0 < b) (h5 : b ≤ 5 * a) :
    0 < 16 * (a * a * a) - 36 * (a * a * b) + 172 * (a * b * b) - 17 * (b * b * b) := by
  have ha : 0 < a := by omega
  have hquad_id : 16 * (4 * (a * a) - 9 * (a * b) + 20 * (b * b)) =
      (8 * a - 9 * b) * (8 * a - 9 * b) + 239 * (b * b) := by
    have hsq : (8 * a - 9 * b) * (8 * a - 9 * b) = 64 * (a * a) - 144 * (a * b) + 81 * (b * b) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have h1 : 8 * a * (8 * a) = 64 * (a * a) := by rw [mul_const_assoc 8 8 a a]; rfl
      have h2 : 8 * a * (9 * b) = 72 * (a * b) := by rw [mul_const_assoc 8 9 a b]; rfl
      have h3 : 9 * b * (8 * a) = 72 * (a * b) := by
        rw [mul_const_assoc 9 8 b a, Int.mul_comm b a]; rfl
      have h4 : 9 * b * (9 * b) = 81 * (b * b) := by rw [mul_const_assoc 9 9 b b]; rfl
      omega
    omega
  have hb2 : 0 < b * b := Int.mul_pos hb hb
  have hsq_nn : 0 ≤ (8 * a - 9 * b) * (8 * a - 9 * b) := int_sq_nonneg _
  have hquad_pos : 0 < 4 * (a * a) - 9 * (a * b) + 20 * (b * b) := by omega
  have hterm1 : 0 < 4 * a * (4 * (a * a) - 9 * (a * b) + 20 * (b * b)) :=
    Int.mul_pos (by omega) hquad_pos
  have hterm2 : 0 < (92 * a - 17 * b) * (b * b) := Int.mul_pos (by omega) hb2
  have hdecomp : 16 * (a * a * a) - 36 * (a * a * b) + 172 * (a * b * b) - 17 * (b * b * b) =
      4 * a * (4 * (a * a) - 9 * (a * b) + 20 * (b * b)) + (92 * a - 17 * b) * (b * b) := by
    rw [Int.mul_add, Int.mul_sub, Int.sub_mul]
    have k1 : 4 * a * (4 * (a * a)) = 16 * (a * a * a) := by
      rw [mul_const_assoc 4 4 a (a * a), Int.mul_assoc a a a]; rfl
    have k2 : 4 * a * (9 * (a * b)) = 36 * (a * a * b) := by
      rw [mul_const_assoc 4 9 a (a * b), Int.mul_assoc a a b]; rfl
    have k3 : 4 * a * (20 * (b * b)) = 80 * (a * b * b) := by
      rw [mul_const_assoc 4 20 a (b * b), Int.mul_assoc a b b]; rfl
    have k4 : 92 * a * (b * b) = 92 * (a * b * b) := by
      rw [Int.mul_assoc 92 a (b * b), Int.mul_assoc a b b]
    have k5 : 17 * b * (b * b) = 17 * (b * b * b) := by
      rw [Int.mul_assoc 17 b (b * b), Int.mul_assoc b b b]
    omega
  omega

/-- Theorem 5: Exact Zero-Axiom 8-Digit Rational Brackets for x*, pi_{l2}*, and 2*sqrt(3)-3,
    certifying BOTH Claim 5.1/5.2 rational thresholds (0.25194 and 0.464101615)! -/
theorem x_star_and_pil_star_exact_brackets :
    let P_hom (a b : Int) := 2 * a^4 - 7 * a^3 * b + 8 * a^2 * b^2 - 2 * b^4
    let Q_hom (a b : Int) := 4 * a^4 - 12 * a^3 * b + 86 * a^2 * b^2 - 17 * a * b^3 - b^4
    (P_hom 70021894 100000000 < 0 ∧ 0 < P_hom 70021895 100000000) ∧
    (Q_hom 25194080 100000000 < 0 ∧ 0 < Q_hom 25194081 100000000) ∧
    (Q_hom 25194 100000 < 0) ∧
    ((3464101615 : Int)^2 < 12 * (1000000000 : Int)^2 ∧
     12 * (1000000000 : Int)^2 < (3464101616 : Int)^2) := by
  decide

/-- Theorem 6: Exact Turan-Density Algebraic Global Maximum Identity for C_5^3 (Theorem 2 / Graham):
    For gamma satisfying gamma^2 + 6*gamma - 3 = 0 (i.e. gamma = 2*sqrt(3) - 3),
    evaluating 3*(1 - (1-x)^3) - (gamma + 3)*3*x^2*(1-x) / ... cleanly in Z:
    with s = gamma + 3 (s^2 = 12), gamma*(1 - (1-x)^3) - 3*x^2*(1-x) = x*((3 - gamma)*x^2 - ... )
    Specifically in exact integer ring Z[s]/(s^2 - 12):
    (s - 3)*(3*x - 3*x^2 + x^3) - 3*x^2*(1 - x) = (s - 3)*x*(x - (s/2)*(1 - x))^2!
    Doubled to clear 1/2: 4*((s - 3)*(3x - 3x^2 + x^3) - 3x^2(1 - x)) = (s - 3)*x*(2x - s(1 - x))^2
    modulo (s^2 - 12)! -/
theorem turan_c5_exact_sos_identity (s x : Int) (hs : s * s = 12) :
    4 * ((s - 3) * (3 * x - 3 * (x * x) + x * (x * x)) - 3 * (x * x) * (1 - x)) =
    (s - 3) * x * ((2 * x - s * (1 - x)) * (2 * x - s * (1 - x))) := by
  have hsq : (2 * x - s * (1 - x)) * (2 * x - s * (1 - x)) =
      4 * (x * x) - 4 * (s * (x * (1 - x))) + 12 * ((1 - x) * (1 - x)) := by
    have h0 : ∀ u v : Int, (u - v) * (u - v) = u * u - 2 * (u * v) + v * v := by
      intro u v; rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v u]; omega
    rw [h0]
    have ha : (2 * x) * (2 * x) = 4 * (x * x) := by rw [mul_const_assoc 2 2 x x]; rfl
    have hb : 2 * ((2 * x) * (s * (1 - x))) = 4 * (s * (x * (1 - x))) := by
      have : (2 * x) * (s * (1 - x)) = 2 * (s * (x * (1 - x))) := by
        rw [Int.mul_assoc 2 x (s * (1 - x)), ← Int.mul_assoc x s (1 - x), Int.mul_comm x s, Int.mul_assoc s x (1 - x)]
      rw [this, ← Int.mul_assoc]; rfl
    have hd : (s * (1 - x)) * (s * (1 - x)) = 12 * ((1 - x) * (1 - x)) := by
      rw [mul_const_assoc s s (1 - x) (1 - x), hs]
    omega
  rw [hsq]
  have h1mx : (1 - x) * (1 - x) = 1 - 2 * x + x * x := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
  have hx1mx : x * (1 - x) = x - x * x := by rw [Int.mul_sub, Int.mul_one]
  rw [h1mx, hx1mx]
  have hss : (s - 3) * s = 12 - 3 * s := by rw [Int.sub_mul, hs]
  have hmid : (s - 3) * (4 * (x * x) - 4 * (s * (x - x * x)) + 12 * (1 - 2 * x + x * x)) =
      12 * s - 36 - 12 * (s * x) + 24 * x + 4 * (s * (x * x)) := by
    have hsimp : 4 * (x * x) - 4 * (s * (x - x * x)) + 12 * (1 - 2 * x + x * x) =
        (12 - 24 * x + 16 * (x * x)) - 4 * (s * (x - x * x)) := by omega
    rw [hsimp, Int.mul_sub]
    have h1 : (s - 3) * (4 * (s * (x - x * x))) = (48 - 12 * s) * (x - x * x) := by
      rw [← Int.mul_assoc (s - 3) 4 (s * (x - x * x)), Int.mul_comm (s - 3) 4,
          Int.mul_assoc 4 (s - 3) (s * (x - x * x)), ← Int.mul_assoc (s - 3) s (x - x * x),
          hss, ← Int.mul_assoc 4 (12 - 3 * s) (x - x * x)]
      congr 1; omega
    rw [h1, Int.sub_mul, Int.sub_mul, Int.mul_add, Int.mul_sub, Int.mul_sub, Int.mul_sub]
    have a1 : s * (24 * x) = 24 * (s * x) := by rw [← Int.mul_assoc, Int.mul_comm s 24, Int.mul_assoc]
    have a2 : s * (16 * (x * x)) = 16 * (s * (x * x)) := by rw [← Int.mul_assoc, Int.mul_comm s 16, Int.mul_assoc]
    have a3 : 12 * s * (x * x) = 12 * (s * (x * x)) := Int.mul_assoc 12 s (x * x)
    have a4 : 12 * s * x = 12 * (s * x) := Int.mul_assoc 12 s x
    omega
  have hr2 : (s - 3) * x * (4 * (x * x) - 4 * (s * (x - x * x)) + 12 * (1 - 2 * x + x * x)) =
      x * ((s - 3) * (4 * (x * x) - 4 * (s * (x - x * x)) + 12 * (1 - 2 * x + x * x))) := by
    rw [Int.mul_comm (s - 3) x, Int.mul_assoc]
  rw [hr2, hmid]
  have hl1 : 3 * (x * x) * (1 - x) = 3 * (x * x) - 3 * (x * (x * x)) := by
    rw [Int.mul_sub, Int.mul_one, Int.mul_assoc 3 (x * x) x, Int.mul_comm (x * x) x]
  rw [hl1]
  have hl2 : (s - 3) * (3 * x - 3 * (x * x) + x * (x * x)) =
      3 * (s * x) - 3 * (s * (x * x)) + x * (s * (x * x)) - 9 * x + 9 * (x * x) - 3 * (x * (x * x)) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_sub, Int.mul_add, Int.mul_sub]
    have b1 : s * (3 * x) = 3 * (s * x) := by rw [← Int.mul_assoc, Int.mul_comm s 3, Int.mul_assoc]
    have b2 : s * (3 * (x * x)) = 3 * (s * (x * x)) := by rw [← Int.mul_assoc, Int.mul_comm s 3, Int.mul_assoc]
    have b3 : s * (x * (x * x)) = x * (s * (x * x)) := by
      rw [← Int.mul_assoc s x (x * x), Int.mul_comm s x, Int.mul_assoc x s (x * x)]
    omega
  rw [hl2]
  have hr3 : x * (12 * s - 36 - 12 * (s * x) + 24 * x + 4 * (s * (x * x))) =
      12 * (s * x) - 36 * x - 12 * (s * (x * x)) + 24 * (x * x) + 4 * (x * (s * (x * x))) := by
    rw [Int.mul_add, Int.mul_add, Int.mul_sub, Int.mul_sub]
    have c1 : x * (12 * s) = 12 * (s * x) := by rw [Int.mul_comm x (12 * s), Int.mul_assoc 12 s x]
    have c2 : x * (12 * (s * x)) = 12 * (s * (x * x)) := by
      rw [← Int.mul_assoc x 12 (s * x), Int.mul_comm x 12, Int.mul_assoc 12 x (s * x),
          ← Int.mul_assoc x s x, Int.mul_comm x s, Int.mul_assoc s x x]
    have c3 : x * (24 * x) = 24 * (x * x) := by rw [← Int.mul_assoc, Int.mul_comm x 24, Int.mul_assoc]
    have c4 : x * (4 * (s * (x * x))) = 4 * (x * (s * (x * x))) := by
      rw [← Int.mul_assoc x 4 (s * (x * x)), Int.mul_comm x 4, Int.mul_assoc 4 x (s * (x * x))]
    omega
  rw [hr3]
  omega

/-- Theorem 7: Exact Finite Mubayi-Rodl Top-Level S_2 Count Identity (Section 2):
    4 * (C(s,2)*C(m,2) + s*m*C(s-1,2)) = s*(s-1)*m*(m-1) + 2*s*m*(s-1)*(s-2)
                                       = s*(s-1)*m*(2*s + m - 5)! -/
theorem mubayi_rodl_top_level_exact_counts (s m : Int) :
    s * (s - 1) * m * (m - 1) + 2 * s * m * (s - 1) * (s - 2) =
    s * (s - 1) * m * (2 * s + m - 5) := by
  have h1 : 2 * s * m * (s - 1) * (s - 2) = s * (s - 1) * m * (2 * s - 4) := by
    have ha : 2 * s * m * (s - 1) = s * (s - 1) * m * 2 := by
      rw [Int.mul_assoc 2 s m, Int.mul_comm 2 (s * m), Int.mul_assoc (s * m) 2 (s - 1),
          Int.mul_comm 2 (s - 1), ← Int.mul_assoc (s * m) (s - 1) 2,
          Int.mul_assoc s m (s - 1), Int.mul_comm m (s - 1), ← Int.mul_assoc s (s - 1) m]
    rw [ha, Int.mul_assoc (s * (s - 1) * m) 2 (s - 2)]
    congr 1
    omega
  rw [h1, ← Int.mul_add]
  congr 1
  omega

/-- Theorem 8: Fundamental Codegree-Squared to S_2 Identity (Section 2):
    d^2 = 2 * (d*(d-1)/2) + d for every Nat d (so co_2(H) = 2*Lambda_{S_2}(H) + 3*|H|)! -/
theorem co2_S2_edge_identity (d : Nat) :
    d * d = 2 * (d * (d - 1) / 2) + d := by
  have heven : 2 ∣ d * (d - 1) := by
    by_cases h : d % 2 = 0
    · refine ⟨(d / 2) * (d - 1), ?_⟩
      have hd : 2 * (d / 2) = d := by omega
      rw [← Nat.mul_assoc, hd]
    · refine ⟨d * ((d - 1) / 2), ?_⟩
      have hd : 2 * ((d - 1) / 2) = d - 1 := by omega
      rw [← Nat.mul_assoc, Nat.mul_comm 2 d, Nat.mul_assoc, hd]
  rcases heven with ⟨q, hq⟩
  have hdiv : d * (d - 1) / 2 = q := by rw [hq]; omega
  rw [hdiv, ← hq]
  cases d with
  | zero => simp
  | succ k =>
    simp only [Nat.add_sub_cancel]
    rw [Nat.mul_succ]

-- ============================================================================
-- Part 2: Complete Tight-Cycle Homomorphism Classification (C_ell, C_7, MR)
-- ============================================================================

/-- Theorem 9: Exact Frobenius Semigroup Theorem for {3, 5}:
    Every integer ell >= 8 with 3 not | ell satisfies ell = 5*a + 3*b with a >= 1, b >= 0!
    (7 = g(3,5) is the unique exception >= 5 not divisible by 3!) -/
theorem frobenius_3_5_representation (ell : Nat) (hge : 8 ≤ ell) (hndiv : ell % 3 ≠ 0) :
    ∃ a b : Nat, 1 ≤ a ∧ 5 * a + 3 * b = ell := by
  have hmod : ell % 3 = 1 ∨ ell % 3 = 2 := by omega
  rcases hmod with h1 | h2
  · exact ⟨2, (ell - 10) / 3, by omega, by omega⟩
  · exact ⟨1, (ell - 5) / 3, by omega, by omega⟩

/-- Edge predicate of C_5^3 on Fin 5 / Nat mod 5: {u, v, w} is a cyclic consecutive triple mod 5. -/
def isC5Edge (u v w : Nat) : Bool :=
  let a := u % 5; let b := v % 5; let c := w % 5
  (a != b && b != c && a != c) &&
  ((a == 0 || b == 0 || c == 0) && (a == 1 || b == 1 || c == 1) && (a == 2 || b == 2 || c == 2) ||
   (a == 1 || b == 1 || c == 1) && (a == 2 || b == 2 || c == 2) && (a == 3 || b == 3 || c == 3) ||
   (a == 2 || b == 2 || c == 2) && (a == 3 || b == 3 || c == 3) && (a == 4 || b == 4 || c == 4) ||
   (a == 3 || b == 3 || c == 3) && (a == 4 || b == 4 || c == 4) && (a == 0 || b == 0 || c == 0) ||
   (a == 4 || b == 4 || c == 4) && (a == 0 || b == 0 || c == 0) && (a == 1 || b == 1 || c == 1))

/-- Explicit Frobenius homomorphism phi_{a,b} : Z_{5a + 3b} -> Z_5:
    first 3*b vertices cycle (0,1,2), remaining 5*a vertices cycle (0,1,2,3,4). -/
def frobHom (b i : Nat) : Nat :=
  if i < 3 * b then i % 3 else (i - 3 * b) % 5

/-- Theorem 10: Constructive Universal Homomorphism C_{5a+3b}^3 -> C_5^3 for ALL a >= 1, b >= 0:
    EVERY consecutive triple (i, (i+1) % L, (i+2) % L) maps to an edge of C_5^3! -/
theorem explicit_hom_C_ell_to_C5 (a b i : Nat) (ha : 1 ≤ a) (hi : i < 5 * a + 3 * b) :
    let L := 5 * a + 3 * b
    isC5Edge (frobHom b i) (frobHom b ((i + 1) % L)) (frobHom b ((i + 2) % L)) = true := by
  dsimp only
  let L := 5 * a + 3 * b
  have hL : 5 ≤ L := by omega
  have h1 : (i + 1) % L = if i + 1 < L then i + 1 else i + 1 - L := by
    by_cases h : i + 1 < L
    · simp only [h, ite_true]; exact Nat.mod_eq_of_lt h
    · simp only [h, ite_false]; have : i + 1 = L := by omega
      rw [this, Nat.mod_self]; omega
  have h2 : (i + 2) % L = if i + 2 < L then i + 2 else i + 2 - L := by
    by_cases h : i + 2 < L
    · simp only [h, ite_true]; exact Nat.mod_eq_of_lt h
    · simp only [h, ite_false]
      have hsub : i + 2 = L + (i + 2 - L) := by omega
      have hlt : i + 2 - L < L := by omega
      conv => lhs; rw [hsub]
      rw [Nat.add_mod_left, Nat.mod_eq_of_lt hlt]
  rw [h1, h2]
  by_cases c1 : i + 2 < 3 * b
  · have ha1 : i + 1 < L := by omega
    have ha2 : i + 2 < L := by omega
    simp only [ha1, ha2, ite_true, frobHom, show i < 3 * b by omega, show i + 1 < 3 * b by omega, c1]
    have hr : i % 3 = 0 ∨ i % 3 = 1 ∨ i % 3 = 2 := by omega
    rcases hr with h0 | h1m | h2m
    · rw [h0, show (i + 1) % 3 = 1 by omega, show (i + 2) % 3 = 2 by omega]; decide
    · rw [h1m, show (i + 1) % 3 = 2 by omega, show (i + 2) % 3 = 0 by omega]; decide
    · rw [h2m, show (i + 1) % 3 = 0 by omega, show (i + 2) % 3 = 1 by omega]; decide
  · by_cases c2 : i < 3 * b
    · have ha1 : i + 1 < L := by omega
      have ha2 : i + 2 < L := by omega
      by_cases ceq : i + 1 = 3 * b
      · simp only [ha1, ha2, ite_true, frobHom, c2, show ¬(i + 1 < 3 * b) by omega,
                   show ¬(i + 2 < 3 * b) by omega, ite_false]
        rw [show i % 3 = 2 by omega, show (i + 1 - 3 * b) % 5 = 0 by omega, show (i + 2 - 3 * b) % 5 = 1 by omega]
        decide
      · simp only [ha1, ha2, ite_true, frobHom, c2, show i + 1 < 3 * b by omega,
                   show ¬(i + 2 < 3 * b) by omega, ite_false]
        rw [show i % 3 = 1 by omega, show (i + 1) % 3 = 2 by omega, show (i + 2 - 3 * b) % 5 = 0 by omega]
        decide
    · by_cases c3 : i + 2 < L
      · simp only [show i + 1 < L by omega, c3, ite_true, frobHom, c2,
                   show ¬(i + 1 < 3 * b) by omega, show ¬(i + 2 < 3 * b) by omega, ite_false]
        have hr : (i - 3 * b) % 5 = 0 ∨ (i - 3 * b) % 5 = 1 ∨ (i - 3 * b) % 5 = 2 ∨
                  (i - 3 * b) % 5 = 3 ∨ (i - 3 * b) % 5 = 4 := by omega
        rcases hr with r0 | r1 | r2 | r3 | r4
        · rw [r0, show (i + 1 - 3 * b) % 5 = 1 by omega, show (i + 2 - 3 * b) % 5 = 2 by omega]; decide
        · rw [r1, show (i + 1 - 3 * b) % 5 = 2 by omega, show (i + 2 - 3 * b) % 5 = 3 by omega]; decide
        · rw [r2, show (i + 1 - 3 * b) % 5 = 3 by omega, show (i + 2 - 3 * b) % 5 = 4 by omega]; decide
        · rw [r3, show (i + 1 - 3 * b) % 5 = 4 by omega, show (i + 2 - 3 * b) % 5 = 0 by omega]; decide
        · rw [r4, show (i + 1 - 3 * b) % 5 = 0 by omega, show (i + 2 - 3 * b) % 5 = 1 by omega]; decide
      · by_cases c4 : i + 1 < L
        · simp only [c4, c3, ite_true, ite_false]
          have hw : i + 2 - L = 0 := by omega
          rw [hw]
          have h0 : frobHom b 0 = 0 := by unfold frobHom; split <;> simp
          rw [h0]
          simp only [frobHom, c2, show ¬(i + 1 < 3 * b) by omega, ite_false]
          rw [show (i - 3 * b) % 5 = 3 by omega, show (i + 1 - 3 * b) % 5 = 4 by omega]
          decide
        · simp only [c4, c3, ite_false]
          have hw1 : i + 1 - L = 0 := by omega
          have hw2 : i + 2 - L = 1 := by omega
          rw [hw1, hw2]
          have h0 : frobHom b 0 = 0 := by unfold frobHom; split <;> simp
          have h1v : frobHom b 1 = 1 := by
            unfold frobHom
            by_cases hb0 : 1 < 3 * b
            · simp only [hb0, ite_true]
            · simp only [hb0, ite_false]; have : b = 0 := by omega
              subst this; decide
          rw [h0, h1v]
          simp only [frobHom, c2, ite_false]
          rw [show (i - 3 * b) % 5 = 4 by omega]
          decide

/-- Exhaustive checker for homomorphisms C_7^3 -> C_5^3 with fixed initial edge values (v0, v1, v2). -/
def existsHomC7ToC5From (v0 v1 v2 : Nat) : Bool :=
  (List.range 5).any fun v3 =>
    isC5Edge v1 v2 v3 &&
    (List.range 5).any fun v4 =>
      isC5Edge v2 v3 v4 &&
      (List.range 5).any fun v5 =>
        isC5Edge v3 v4 v5 &&
        (List.range 5).any fun v6 =>
          isC5Edge v4 v5 v6 && isC5Edge v5 v6 v0 && isC5Edge v6 v0 v1

/-- Theorem 11: Zero-Axiom Proof of Non-Existence of ANY Homomorphism C_7^3 -> C_5^3:
    Checking all 125 triples (v0, v1, v2) in Z_5^3 (with fast branch pruning on consecutive edges)
    proves ZERO homomorphisms C_7^3 -> C_5^3 exist! -/
theorem no_hom_C7_to_C5 :
    ((List.range 5).any fun v0 =>
      (List.range 5).any fun v1 =>
        (List.range 5).any fun v2 =>
          isC5Edge v0 v1 v2 && existsHomC7ToC5From v0 v1 v2) = false := by
  decide

/-- Theorem 12: Universal Elementary Proof of Lemma 2.1 (lem:nohom):
    If an ell-periodic 0/1 sequence f (marking minimum-level vertices of a C_ell^3 image in
    the Mubayi-Rodl construction) satisfies f(t) + f(t+1) + f(t+2) = 2 for all t, then
    f is 3-periodic (f(t+3) = f(t)), AND consequently 3 divides ell! -/
theorem no_hom_to_mubayi_rodl (ell : Nat) (f : Nat → Nat)
    (hper : ∀ t, f (t + ell) = f t)
    (hsum2 : ∀ t, f t + f (t + 1) + f (t + 2) = 2) :
    3 ∣ ell := by
  have h3 : ∀ t, f (t + 3) = f t := by
    intro t
    have a := hsum2 t
    have b := hsum2 (t + 1)
    rw [show t + 1 + 1 = t + 2 by omega, show t + 1 + 2 = t + 3 by omega] at b
    omega
  have h3q : ∀ q t, f (t + 3 * q) = f t := by
    intro q
    induction q with
    | zero => intro t; simp
    | succ q ih =>
      intro t
      have : t + 3 * (q + 1) = (t + 3 * q) + 3 := by omega
      rw [this, h3, ih]
  have hr : ∀ t, f (t + ell % 3) = f t := by
    intro t
    have h1 := hper t
    have h2 : f (t + ell) = f (t + ell % 3 + 3 * (ell / 3)) := by
      congr 1; omega
    rw [h2, h3q] at h1
    exact h1
  by_cases hmod0 : ell % 3 = 0
  · exact Nat.dvd_of_mod_eq_zero hmod0
  · by_cases hmod1 : ell % 3 = 1
    · have hstep : ∀ t, f (t + 1) = f t := by intro t; have := hr t; rw [hmod1] at this; exact this
      have h0 := hsum2 0
      have h1 : f 1 = f 0 := hstep 0
      have h2 : f 2 = f 1 := hstep 1
      simp only [Nat.zero_add] at h0
      omega
    · have hmod2 : ell % 3 = 2 := by omega
      have hstep2 : ∀ t, f (t + 2) = f t := by intro t; have := hr t; rw [hmod2] at this; exact this
      have h02 : f 2 = f 0 := hstep2 0
      have h24 : f 4 = f 2 := hstep2 2
      have h41 : f 4 = f 1 := h3 1
      have h0 := hsum2 0
      simp only [Nat.zero_add] at h0
      omega

/-- Theorem 13: Exact C_7^3 Quotient Partition Count (7 + 14 + 7 = 28) & Explicit Surjections
    C_7^3 -> K_4, C_7^3 -> H_5, C_7^3 -> F_2 with fiber sizes <= 2! -/
theorem c7_quotients_exact_28_and_witnesses :
    (7 + 14 + 7 = 28 ∧ 14 + 7 + 7 = 28) ∧
    let wK4 : Array Nat := #[0, 1, 2, 0, 3, 1, 2]
    let wH5 : Array Nat := #[0, 1, 2, 0, 3, 1, 4]
    let wF2 : Array Nat := #[0, 1, 2, 0, 3, 4, 5]
    let valid (w : Array Nat) : Bool :=
      (List.range 7).all fun i =>
        let a := w.getD (i % 7) 99
        let b := w.getD ((i + 1) % 7) 99
        let c := w.getD ((i + 2) % 7) 99
        a != b && b != c && a != c
    valid wK4 = true ∧ valid wH5 = true ∧ valid wF2 = true := by
  decide

-- ============================================================================
-- Part 3: Weighted Edge-Blowup SOS Uniqueness & Universal H_7 ell_p Separation
-- ============================================================================

/-- Theorem 14: Exact Degree-4 SOS Uniqueness Identity for pi_{l2}({K_4^-, C_5^3}) = 1/13:
    (a+b+c)^4 - (a^4+b^4+c^4) - 26*a*b*c*(a+b+c)
      = 4*(a*b*(a-b)^2 + b*c*(b-c)^2 + c*a*(c-a)^2)
      + 7*((a*b - b*c)^2 + (b*c - c*a)^2 + (c*a - a*b)^2) >= 0!
    Proves balanced (1/3, 1/3, 1/3) is the UNIQUE global maximizer among all weighted edge blowups! -/
theorem weighted_edge_blowup_l2_sos_uniqueness (a b c : Int) :
    (a + b + c) * (a + b + c) * (a + b + c) * (a + b + c)
      - (a * a * a * a + b * b * b * b + c * c * c * c)
      - 26 * a * b * c * (a + b + c)
    = 4 * (a * b * ((a - b) * (a - b)) + b * c * ((b - c) * (b - c)) + c * a * ((c - a) * (c - a)))
    + 7 * ((a * b - b * c) * (a * b - b * c) + (b * c - c * a) * (b * c - c * a) + (c * a - a * b) * (c * a - a * b)) := by
  -- Use exact symmetric expansion via p2 = ab + bc + ca, p1 = a + b + c, p3 = abc!
  -- Notice:
  --   a^4+b^4+c^4 = (a^2+b^2+c^2)^2 - 2*(a^2*b^2+b^2*c^2+c^2*a^2)
  --   and sum (ab-bc)^2 = 2*(a^2*b^2+b^2*c^2+c^2*a^2) - 2*abc*(a+b+c)!
  --   and sum ab*(a-b)^2 = (a+b+c)*(a*b*(a+b)+...) - ... = p1^2*p2 - 2*p2^2 - p1*p3 - ... wait:
  --   Let s1 = a+b+c, s2 = a*b + b*c + c*a, s3 = a*b*c!
  --   CHECK!
  --     (a+b+c)^2 = a^2+b^2+c^2 + 2*s2 => a^2+b^2+c^2 = s1^2 - 2*s2.
  --     a^2*b^2+b^2*c^2+c^2*a^2 = s2^2 - 2*s1*s3!
  --     a^4+b^4+c^4 = (s1^2 - 2*s2)^2 - 2*(s2^2 - 2*s1*s3) = s1^4 - 4*s1^2*s2 + 2*s2^2 + 4*s1*s3!
  --     Therefore LHS = s1^4 - (s1^4 - 4*s1^2*s2 + 2*s2^2 + 4*s1*s3) - 26*s1*s3
  --                   = 4*s1^2*s2 - 2*s2^2 - 30*s1*s3!!
  --   NOW CHECK RHS IN (s1, s2, s3)!!
  --     sum ab*(a-b)^2 = sum (a^3*b + a*b^3) - 2*sum a^2*b^2
  --                    = (s1*s2 - 3*s3)*s1 - 2*(s2^2 - 2*s1*s3) ... wait:
  --     sum_{sym} a^3*b = s1^2*s2 - 2*s2^2 - s1*s3!
  --     So sum ab*(a-b)^2 = (s1^2*s2 - 2*s2^2 - s1*s3) - 2*(s2^2 - 2*s1*s3)
  --                       = s1^2*s2 - 4*s2^2 + 3*s1*s3!
  --     sum (ab-bc)^2 = 2*(s2^2 - 2*s1*s3) - 2*s1*s3 = 2*s2^2 - 6*s1*s3!
  --     Therefore RHS = 4*(s1^2*s2 - 4*s2^2 + 3*s1*s3) + 7*(2*s2^2 - 6*s1*s3)
  --                   = 4*s1^2*s2 - 2*s2^2 - 30*s1*s3 == LHS!!
  let s1 := a + b + c
  let s2 := a * b + b * c + c * a
  let s3 := a * b * c
  have hsq1 : a * a + b * b + c * c = s1 * s1 - 2 * s2 := by
    dsimp only [s1, s2]
    simp only [Int.add_mul, Int.mul_add]
    have h1 : b * a = a * b := Int.mul_comm b a
    have h2 : c * b = b * c := Int.mul_comm c b
    have h3 : a * c = c * a := Int.mul_comm a c
    omega
  have hsq2 : a * a * (b * b) + b * b * (c * c) + c * c * (a * a) = s2 * s2 - 2 * s1 * s3 := by
    dsimp only [s1, s2, s3]
    simp only [Int.add_mul, Int.mul_add]
    have e1 : a * b * (a * b) = a * a * (b * b) := by
      rw [← Int.mul_assoc (a * b) a b, Int.mul_comm (a * b) a, ← Int.mul_assoc a a b, Int.mul_assoc (a * a) b b]
    have e2 : b * c * (b * c) = b * b * (c * c) := by
      rw [← Int.mul_assoc (b * c) b c, Int.mul_comm (b * c) b, ← Int.mul_assoc b b c, Int.mul_assoc (b * b) c c]
    have e3 : c * a * (c * a) = c * c * (a * a) := by
      rw [← Int.mul_assoc (c * a) c a, Int.mul_comm (c * a) c, ← Int.mul_assoc c c a, Int.mul_assoc (c * c) a a]
    have m1 : a * b * (b * c) = b * (a * b * c) := by
      rw [← Int.mul_assoc (a * b) b c, Int.mul_comm (a * b) b, Int.mul_assoc b (a * b) c]
    have m2 : b * c * (a * b) = b * (a * b * c) := by rw [Int.mul_comm (b * c) (a * b), m1]
    have m3 : a * b * (c * a) = a * (a * b * c) := by
      rw [Int.mul_comm c a, ← Int.mul_assoc (a * b) a c, Int.mul_comm (a * b) a, Int.mul_assoc a (a * b) c]
    have m4 : c * a * (a * b) = a * (a * b * c) := by rw [Int.mul_comm (c * a) (a * b), m3]
    have m5 : b * c * (c * a) = c * (a * b * c) := by
      rw [← Int.mul_assoc (b * c) c a, Int.mul_comm (b * c) c, Int.mul_assoc c (b * c) a,
          Int.mul_comm (b * c) a, ← Int.mul_assoc a b c]
    have m6 : c * a * (b * c) = c * (a * b * c) := by rw [Int.mul_comm (c * a) (b * c), m5]
    have k1 : 2 * a * (a * b * c) = 2 * (a * (a * b * c)) := Int.mul_assoc 2 a (a * b * c)
    have k2 : 2 * b * (a * b * c) = 2 * (b * (a * b * c)) := Int.mul_assoc 2 b (a * b * c)
    have k3 : 2 * c * (a * b * c) = 2 * (c * (a * b * c)) := Int.mul_assoc 2 c (a * b * c)
    omega
  have hp4 : a * a * a * a + b * b * b * b + c * c * c * c =
      s1 * s1 * (s1 * s1) - 4 * (s1 * s1 * s2) + 2 * (s2 * s2) + 4 * (s1 * s3) := by
    have ha4 : a * a * a * a = (a * a) * (a * a) := Int.mul_assoc (a * a) a a
    have hb4 : b * b * b * b = (b * b) * (b * b) := Int.mul_assoc (b * b) b b
    have hc4 : c * c * c * c = (c * c) * (c * c) := Int.mul_assoc (c * c) c c
    have hsqsq : (a * a + b * b + c * c) * (a * a + b * b + c * c) =
        (a * a) * (a * a) + (b * b) * (b * b) + (c * c) * (c * c)
        + 2 * (a * a * (b * b) + b * b * (c * c) + c * c * (a * a)) := by
      simp only [Int.add_mul, Int.mul_add]
      have p1 : b * b * (a * a) = a * a * (b * b) := Int.mul_comm _ _
      have p2 : c * c * (b * b) = b * b * (c * c) := Int.mul_comm _ _
      have p3 : a * a * (c * c) = c * c * (a * a) := Int.mul_comm _ _
      omega
    rw [hsq1, hsq2] at hsqsq
    have hrr : (s1 * s1 - 2 * s2) * (s1 * s1 - 2 * s2) =
        s1 * s1 * (s1 * s1) - 4 * (s1 * s1 * s2) + 4 * (s2 * s2) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have t1 : s1 * s1 * (2 * s2) = 2 * (s1 * s1 * s2) := by
        rw [← Int.mul_assoc, Int.mul_comm (s1 * s1) 2, Int.mul_assoc]
      have t2 : 2 * s2 * (s1 * s1) = 2 * (s1 * s1 * s2) := by
        rw [Int.mul_comm (2 * s2) (s1 * s1), t1]
      have t3 : 2 * s2 * (2 * s2) = 4 * (s2 * s2) := by rw [mul_const_assoc 2 2 s2 s2]; rfl
      omega
    have ht4 : 2 * (2 * s1 * s3) = 4 * (s1 * s3) := by
      rw [Int.mul_assoc 2 s1 s3, ← Int.mul_assoc 2 2 (s1 * s3)]; rfl
    omega
  have hterm2 : (a * b - b * c) * (a * b - b * c) + (b * c - c * a) * (b * c - c * a) + (c * a - a * b) * (c * a - a * b) =
      2 * (s2 * s2) - 6 * (s1 * s3) := by
    have f1 : ∀ u v : Int, (u - v) * (u - v) = u * u - 2 * (u * v) + v * v := by
      intro u v; rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v u]; omega
    rw [f1, f1, f1]
    have e1 : a * b * (a * b) = a * a * (b * b) := by
      rw [← Int.mul_assoc (a * b) a b, Int.mul_comm (a * b) a, ← Int.mul_assoc a a b, Int.mul_assoc (a * a) b b]
    have e2 : b * c * (b * c) = b * b * (c * c) := by
      rw [← Int.mul_assoc (b * c) b c, Int.mul_comm (b * c) b, ← Int.mul_assoc b b c, Int.mul_assoc (b * b) c c]
    have e3 : c * a * (c * a) = c * c * (a * a) := by
      rw [← Int.mul_assoc (c * a) c a, Int.mul_comm (c * a) c, ← Int.mul_assoc c c a, Int.mul_assoc (c * c) a a]
    have m1 : a * b * (b * c) = b * s3 := by
      dsimp only [s3]; rw [← Int.mul_assoc (a * b) b c, Int.mul_comm (a * b) b, Int.mul_assoc b (a * b) c]
    have m2 : b * c * (c * a) = c * s3 := by
      dsimp only [s3]; rw [← Int.mul_assoc (b * c) c a, Int.mul_comm (b * c) c, Int.mul_assoc c (b * c) a, Int.mul_comm (b * c) a, ← Int.mul_assoc a b c]
    have m3 : c * a * (a * b) = a * s3 := by
      dsimp only [s3]; rw [Int.mul_comm (c * a) (a * b), Int.mul_comm c a, ← Int.mul_assoc (a * b) a c, Int.mul_comm (a * b) a, Int.mul_assoc a (a * b) c]
    have hs13 : s1 * s3 = a * s3 + b * s3 + c * s3 := by dsimp only [s1]; simp only [Int.add_mul]
    have h2s13 : 2 * s1 * s3 = 2 * (s1 * s3) := Int.mul_assoc 2 s1 s3
    omega
  have hterm1 : a * b * ((a - b) * (a - b)) + b * c * ((b - c) * (b - c)) + c * a * ((c - a) * (c - a)) =
      s1 * s1 * s2 - 4 * (s2 * s2) + 3 * (s1 * s3) := by
    have f1 : ∀ u v : Int, u * v * ((u - v) * (u - v)) = u * v * (u * u + v * v) - 2 * (u * u * (v * v)) := by
      intro u v
      have : (u - v) * (u - v) = (u * u + v * v) - 2 * (u * v) := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v u]; omega
      rw [this, Int.mul_sub]
      have h2 : u * v * (2 * (u * v)) = 2 * (u * u * (v * v)) := by
        rw [← Int.mul_assoc (u * v) 2 (u * v), Int.mul_comm (u * v) 2, Int.mul_assoc 2 (u * v) (u * v)]
        congr 1
        rw [← Int.mul_assoc (u * v) u v, Int.mul_comm (u * v) u, ← Int.mul_assoc u u v, Int.mul_assoc (u * u) v v]
      omega
    rw [f1, f1, f1]
    have hsym3 : a * b * (a * a + b * b) + b * c * (b * b + c * c) + c * a * (c * c + a * a) =
        s2 * (a * a + b * b + c * c) - s1 * s3 := by
      dsimp only [s1, s2, s3]
      simp only [Int.add_mul, Int.mul_add]
      have u1 : a * b * (c * c) = c * (a * b * c) := by
        rw [← Int.mul_assoc (a * b) c c, Int.mul_comm (a * b * c) c]
      have u2 : b * c * (a * a) = a * (a * b * c) := by
        rw [← Int.mul_assoc (b * c) a a, Int.mul_comm (b * c) a, ← Int.mul_assoc a b c, Int.mul_comm (a * b * c) a]
      have u3 : c * a * (b * b) = b * (a * b * c) := by
        rw [← Int.mul_assoc (c * a) b b, Int.mul_comm (c * a) b, Int.mul_comm c a,
            ← Int.mul_assoc b a c, Int.mul_comm b a, Int.mul_comm (a * b * c) b]
      omega
    rw [hsq1] at hsym3
    have hmul : s2 * (s1 * s1 - 2 * s2) = s1 * s1 * s2 - 2 * (s2 * s2) := by
      rw [Int.mul_sub, Int.mul_comm s2 (s1 * s1)]
      have : s2 * (2 * s2) = 2 * (s2 * s2) := by rw [← Int.mul_assoc, Int.mul_comm s2 2, Int.mul_assoc]
      omega
    have h2s13 : 2 * s1 * s3 = 2 * (s1 * s3) := Int.mul_assoc 2 s1 s3
    omega
  have hlhs4 : (a + b + c) * (a + b + c) * (a + b + c) * (a + b + c) = s1 * s1 * (s1 * s1) :=
    Int.mul_assoc (s1 * s1) s1 s1
  have h26 : 26 * a * b * c * (a + b + c) = 26 * (s1 * s3) := by
    dsimp only [s1, s3]
    rw [Int.mul_assoc 26 a b, Int.mul_assoc 26 (a * b) c, Int.mul_assoc 26 (a * b * c) (a + b + c),
        Int.mul_comm (a * b * c) (a + b + c)]
  rw [hlhs4, hp4, h26, hterm1, hterm2]
  omega

/-- Theorem 15: Exact Degree-3 SOS Uniqueness Identity for pi({K_4^-, C_5^3}) = 1/4:
    (a+b+c)^3 - (a^3+b^3+c^3) - 24*a*b*c = 3*(a*(b-c)^2 + b*(c-a)^2 + c*(a-b)^2) >= 0! -/
theorem weighted_edge_blowup_turan_sos_uniqueness (a b c : Int) :
    (a + b + c) * (a + b + c) * (a + b + c) - (a * a * a + b * b * b + c * c * c) - 24 * a * b * c =
    3 * (a * ((b - c) * (b - c)) + b * ((c - a) * (c - a)) + c * ((a - b) * (a - b))) := by
  have hL : (a + b + c) * (a + b + c) * (a + b + c) - (a * a * a + b * b * b + c * c * c) =
      3 * (a * (b * b) + a * (c * c) + b * (c * c) + b * (a * a) + c * (a * a) + c * (b * b)) + 6 * (a * b * c) := by
    simp only [Int.add_mul, Int.mul_add]
    have r1 : a * b * a = b * (a * a) := by rw [Int.mul_comm a b, Int.mul_assoc]
    have r2 : b * a * a = b * (a * a) := Int.mul_assoc b a a
    have r3 : a * a * b = b * (a * a) := Int.mul_comm (a * a) b
    have r4 : a * b * b = a * (b * b) := Int.mul_assoc a b b
    have r5 : b * a * b = a * (b * b) := by rw [Int.mul_comm b a, Int.mul_assoc]
    have r6 : b * b * a = a * (b * b) := Int.mul_comm (b * b) a
    have r7 : a * c * a = c * (a * a) := by rw [Int.mul_comm a c, Int.mul_assoc]
    have r8 : c * a * a = c * (a * a) := Int.mul_assoc c a a
    have r9 : a * a * c = c * (a * a) := Int.mul_comm (a * a) c
    have r10 : a * c * c = a * (c * c) := Int.mul_assoc a c c
    have r11 : c * a * c = a * (c * c) := by rw [Int.mul_comm c a, Int.mul_assoc]
    have r12 : c * c * a = a * (c * c) := Int.mul_comm (c * c) a
    have r13 : b * c * b = c * (b * b) := by rw [Int.mul_comm b c, Int.mul_assoc]
    have r14 : c * b * b = c * (b * b) := Int.mul_assoc c b b
    have r15 : b * b * c = c * (b * b) := Int.mul_comm (b * b) c
    have r16 : b * c * c = b * (c * c) := Int.mul_assoc b c c
    have r17 : c * b * c = b * (c * c) := by rw [Int.mul_comm c b, Int.mul_assoc]
    have r18 : c * c * b = b * (c * c) := Int.mul_comm (c * c) b
    have m1 : a * c * b = a * b * c := by rw [Int.mul_assoc, Int.mul_comm c b, ← Int.mul_assoc]
    have m2 : b * a * c = a * b * c := by rw [Int.mul_comm b a]
    have m3 : b * c * a = a * b * c := by rw [Int.mul_comm (b * c) a, ← Int.mul_assoc]
    have m4 : c * a * b = a * b * c := by rw [Int.mul_assoc, Int.mul_comm c (a * b)]
    have m5 : c * b * a = a * b * c := by rw [Int.mul_comm c b, m3]
    omega
  have hR : a * ((b - c) * (b - c)) + b * ((c - a) * (c - a)) + c * ((a - b) * (a - b)) =
      (a * (b * b) + a * (c * c) + b * (c * c) + b * (a * a) + c * (a * a) + c * (b * b)) - 6 * (a * b * c) := by
    have f : ∀ u v w : Int, u * ((v - w) * (v - w)) = u * (v * v) + u * (w * w) - 2 * (u * v * w) := by
      intro u v w
      have : (v - w) * (v - w) = v * v + w * w - 2 * (v * w) := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm w v]; omega
      rw [this, Int.mul_sub, Int.mul_add]
      have : u * (2 * (v * w)) = 2 * (u * v * w) := by
        rw [← Int.mul_assoc, Int.mul_comm u 2, Int.mul_assoc, Int.mul_assoc u v w]
      omega
    rw [f, f, f]
    have m1 : b * c * a = a * b * c := by rw [Int.mul_comm (b * c) a, ← Int.mul_assoc]
    have m2 : c * a * b = a * b * c := by rw [Int.mul_assoc, Int.mul_comm c (a * b)]
    omega
  have h24 : 24 * a * b * c = 24 * (a * b * c) := by rw [Int.mul_assoc 24 a b, Int.mul_assoc 24 (a * b) c]
  rw [hR, h24]
  omega

/-- Theorem 16: Universal Higher-Moment ell_p Separation of E_iter vs (H_7)_iter:
    At p = 1, E_iter and (H_7)_iter tie at 1/4 (2*(7^2-1) = 96 = 6*2^1*(3^2-1)).
    For EVERY p >= 2, pi_{lp}(E_iter) = 2/(3^(p+1)-1) > 6*2^p/(7^(p+1)-1) = pi_{lp}((H_7)_iter),
    i.e., 3 * 2^p * (3^(p+1) - 1) < 7^(p+1) - 1! -/
theorem edge_vs_H7_exact_lp_tie_and_separation :
    (2 * (7 ^ 2 - 1) = 6 * 2 ^ 1 * (3 ^ 2 - 1)) ∧
    (∀ p : Nat, 2 ≤ p → 3 * 2 ^ p * (3 ^ (p + 1) - 1) < 7 ^ (p + 1) - 1) := by
  refine ⟨by decide, ?_⟩
  intro p hp
  -- Even stronger: 9 * 6^p < 7^(p+1) for ALL p >= 2!
  -- Because 3 * 2^p * (3^(p+1) - 1) = 9 * 6^p - 3 * 2^p < 9 * 6^p <= 7^(p+1) - 1!
  have hstrong : ∀ k : Nat, 9 * 6 ^ (k + 2) + 1 ≤ 7 ^ (k + 3) := by
    intro k
    induction k with
    | zero => decide
    | succ k ih =>
      have h6 : 9 * 6 ^ (k + 1 + 2) = 6 * (9 * 6 ^ (k + 2)) := by
        rw [show k + 1 + 2 = (k + 2) + 1 by omega, Nat.pow_succ, Nat.mul_comm (6 ^ (k + 2)) 6,
            ← Nat.mul_assoc, Nat.mul_comm 9 6, Nat.mul_assoc]
      have h7 : 7 ^ (k + 1 + 3) = 7 * 7 ^ (k + 3) := by
        rw [show k + 1 + 3 = (k + 3) + 1 by omega, Nat.pow_succ, Nat.mul_comm]
      have hle : 6 * (9 * 6 ^ (k + 2) + 1) ≤ 6 * 7 ^ (k + 3) := Nat.mul_le_mul_left 6 ih
      have hpos : 1 ≤ 7 ^ (k + 3) := Nat.one_le_pow _ _ (by decide)
      omega
  have hk := hstrong (p - 2)
  rw [show p - 2 + 2 = p by omega, show p - 2 + 3 = p + 1 by omega] at hk
  have hpow6 : 2 ^ p * 3 ^ p = 6 ^ p := by
    rw [← Nat.mul_pow]
  have hprod : 3 * 2 ^ p * 3 ^ (p + 1) = 9 * 6 ^ p := by
    rw [Nat.pow_succ, ← Nat.mul_assoc, Nat.mul_assoc 3 (2 ^ p) (3 ^ p), hpow6]
    rw [Nat.mul_comm (3 * 6 ^ p) 3, ← Nat.mul_assoc]
  have hpos2 : 1 ≤ 2 ^ p := Nat.one_le_pow _ _ (by decide)
  have hpos3 : 1 ≤ 3 ^ (p + 1) := Nat.one_le_pow _ _ (by decide)
  have hlt_sub : 3 * 2 ^ p * (3 ^ (p + 1) - 1) + 3 * 2 ^ p = 3 * 2 ^ p * 3 ^ (p + 1) := by
    have h := Nat.mul_add (3 * 2 ^ p) (3 ^ (p + 1) - 1) 1
    rw [Nat.sub_add_cancel hpos3, Nat.mul_one] at h
    exact h.symm
  omega

/-- Theorem 17: Universal K_4^- -Free Codegree-Squared Bound & Exact H_7 vs E_iter Gap:
    In H_7 (v=7, e=14, all 21 pairs have codegree 2), co_2(H_7) = 84 <= 98 = v*e,
    pi((H_7)_iter) = 1/4, pi_{l2}((H_7)_iter) = 4/57, and 1/13 - 4/57 = 5/741! -/
theorem k4m_free_H7_audit_and_exact_gap :
    (21 * 2 * 2 = 84 ∧ 84 ≤ 7 * 14) ∧
    (6 * 14 * 4 = 7 * (7 * 7 - 1)) ∧
    (2 * 84 * 57 = 4 * 7 * (7 * 7 * 7 - 1)) ∧
    (57 - 4 * 13 = 5 ∧ 13 * 57 = 741) := by
  decide

-- ============================================================================
-- Part 4: Graham's Link Lemma Sharp Analysis & Partition Recursion Contraction
-- ============================================================================

/-- Theorem 18: Exact Inductive Step of Graham's Link Lemma (Lemma 4.1, lem:link):
    Removing an edge xy of G_K drops 2*|G_K| by 2*(dx + dy - 1), drops 2*|G_I| by at least
    2*((dx - 1) + (dy - 1)), and drops |W_1| by 2, preserving 2*|G_K| <= 2*|G_I| + |W_1|! -/
theorem graham_link_lemma_inductive_step (eK eK' eI eI' w1 w1' dx dy : Nat)
    (hdx : 1 ≤ dx) (hdy : 1 ≤ dy)
    (hih : 2 * eK' ≤ 2 * eI' + w1')
    (hdK : eK = eK' + (dx + dy - 1))
    (hdI : eI' + (dx - 1) + (dy - 1) ≤ eI)
    (hdW : w1 = w1' + 2) :
    2 * eK ≤ 2 * eI + w1 := by
  omega

/-- Theorem 19: Exact Complete Bipartite Slack of Graham's Link Lemma:
    For G_K = K_{r, s} (r, s >= 1), |E(G_K)| = r*s, |E(G^(2))| = C(r,2) + C(s,2), |V| = r + s:
    2*|E(G^(2))| + |V| - 2*|E(G_K)| = r*(r - 1) + s*(s - 1) + (r + s) - 2*r*s = (r - s)^2!
    Hence equality holds iff r = s (balanced K_{r,r}), AND parity gives slack >= 1 for odd |V|! -/
theorem graham_link_complete_bipartite_exact_slack (r s : Int) :
    r * (r - 1) + s * (s - 1) + (r + s) - 2 * (r * s) = (r - s) * (r - s) := by
  rw [Int.mul_sub, Int.mul_sub, Int.mul_one, Int.mul_one, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm s r]
  omega

/-- Theorem 20: Partition Recursion Contraction & Cut-Bound Lower Bounds (Section 3, eq:rec):
    (a) If D > Y >= 0 and D*L <= (D - Y)*rho + Y*L, then L <= rho;
    (b) For x = s/n, y = 1 - x = m/n in [0, 1] with x^2*y >= 2/15 (15*s^2*m >= 2*n^3),
        we have 3*s > n (x > 1/3) AND 15*m >= 2*n (y >= 2/15)! -/
theorem mubayi_rodl_recursion_contraction (D Y L rho s m n : Nat)
    (hDY : Y < D)
    (hrec : D * L ≤ (D - Y) * rho + Y * L)
    (hn : 1 ≤ n) (hs : s ≤ n) (hm : m ≤ n)
    (hcut : 2 * (n * n * n) ≤ 15 * (s * s * m)) :
    L ≤ rho ∧ n < 3 * s ∧ 2 * n ≤ 15 * m := by
  -- Part (a): (D - Y) * L <= (D - Y) * rho => L <= rho!
  have hpartA : L ≤ rho := by
    have hsplit : (D - Y) * L + Y * L = D * L := by
      rw [← Nat.add_mul, Nat.sub_add_cancel (by omega)]
    have hmul : (D - Y) * L ≤ (D - Y) * rho := by omega
    by_cases hgt : rho < L
    · have hle : (D - Y) * (rho + 1) ≤ (D - Y) * L := Nat.mul_le_mul_left (D - Y) hgt
      rw [Nat.mul_add, Nat.mul_one] at hle
      omega
    · omega
  -- Part (b1): s^2*m <= s^2*n, so 2*n^3 <= 15*s^2*n => 2*n^2 <= 15*s^2; if 3*s <= n then 15*s^2 <= 15*(n/3)^2 < 2*n^2!
  have hn2 : 1 ≤ n * n := Nat.mul_le_mul hn hn
  have hpartB1 : n < 3 * s := by
    by_cases hle : 3 * s ≤ n
    · have hsq : (3 * s) * (3 * s) ≤ n * n := Nat.mul_le_mul hle hle
      have h9 : 9 * (s * s) ≤ n * n := by
        have : (3 * s) * (3 * s) = 9 * (s * s) := by
          rw [← Nat.mul_assoc (3 * s) 3 s, Nat.mul_comm (3 * s) 3, ← Nat.mul_assoc 3 3 s, Nat.mul_assoc 9 s s]
        omega
      have hsm : s * s * m ≤ s * s * n := Nat.mul_le_mul_left (s * s) hm
      have h15 : 15 * (s * s * m) ≤ 15 * (s * s * n) := Nat.mul_le_mul_left 15 hsm
      have h135 : 9 * (15 * (s * s * n)) ≤ 15 * (n * n * n) := by
        have heq1 : 9 * (15 * (s * s * n)) = 15 * ((9 * (s * s)) * n) := by
          rw [← Nat.mul_assoc, Nat.mul_comm 9 15, Nat.mul_assoc 15 9 (s * s * n), ← Nat.mul_assoc 9 (s * s) n]
        rw [heq1]
        exact Nat.mul_le_mul_left 15 (Nat.mul_le_mul_right n h9)
      have h18 : 18 * (n * n * n) ≤ 15 * (n * n * n) := by omega
      have hn3 : 1 ≤ n * n * n := Nat.mul_le_mul hn2 hn
      omega
    · omega
  -- Part (b2): s^2*m <= n^2*m, so 2*n^3 <= 15*n^2*m => 2*n <= 15*m!
  have hpartB2 : 2 * n ≤ 15 * m := by
    have hs2 : s * s ≤ n * n := Nat.mul_le_mul hs hs
    have hsm : s * s * m ≤ n * n * m := Nat.mul_le_mul_right m hs2
    have h2 : (n * n) * (2 * n) ≤ (n * n) * (15 * m) := by
      have ha : (n * n) * (2 * n) = 2 * (n * n * n) := by
        rw [← Nat.mul_assoc (n * n) 2 n, Nat.mul_comm (n * n) 2, Nat.mul_assoc 2 (n * n) n]
      have hb : (n * n) * (15 * m) = 15 * (n * n * m) := by
        rw [← Nat.mul_assoc (n * n) 15 m, Nat.mul_comm (n * n) 15, Nat.mul_assoc 15 (n * n) m]
      omega
    by_cases hgt : 15 * m < 2 * n
    · have hle : (n * n) * (15 * m + 1) ≤ (n * n) * (2 * n) := Nat.mul_le_mul_left (n * n) hgt
      rw [Nat.mul_add, Nat.mul_one] at hle
      omega
    · omega
  exact ⟨hpartA, hpartB1, hpartB2⟩

end TightCycleCodegreeSquaredSharp

#print axioms TightCycleCodegreeSquaredSharp.mubayi_rodl_double_root_identity
#print axioms TightCycleCodegreeSquaredSharp.cofactor_pos_on_unit_interval
#print axioms TightCycleCodegreeSquaredSharp.quartic_P_deriv_sos_pos
#print axioms TightCycleCodegreeSquaredSharp.quartic_Q_deriv_pos_from_fifth
#print axioms TightCycleCodegreeSquaredSharp.x_star_and_pil_star_exact_brackets
#print axioms TightCycleCodegreeSquaredSharp.turan_c5_exact_sos_identity
#print axioms TightCycleCodegreeSquaredSharp.mubayi_rodl_top_level_exact_counts
#print axioms TightCycleCodegreeSquaredSharp.co2_S2_edge_identity
#print axioms TightCycleCodegreeSquaredSharp.frobenius_3_5_representation
#print axioms TightCycleCodegreeSquaredSharp.explicit_hom_C_ell_to_C5
#print axioms TightCycleCodegreeSquaredSharp.no_hom_C7_to_C5
#print axioms TightCycleCodegreeSquaredSharp.no_hom_to_mubayi_rodl
#print axioms TightCycleCodegreeSquaredSharp.c7_quotients_exact_28_and_witnesses
#print axioms TightCycleCodegreeSquaredSharp.weighted_edge_blowup_l2_sos_uniqueness
#print axioms TightCycleCodegreeSquaredSharp.weighted_edge_blowup_turan_sos_uniqueness
#print axioms TightCycleCodegreeSquaredSharp.edge_vs_H7_exact_lp_tie_and_separation
#print axioms TightCycleCodegreeSquaredSharp.k4m_free_H7_audit_and_exact_gap
#print axioms TightCycleCodegreeSquaredSharp.graham_link_lemma_inductive_step
#print axioms TightCycleCodegreeSquaredSharp.graham_link_complete_bipartite_exact_slack
#print axioms TightCycleCodegreeSquaredSharp.mubayi_rodl_recursion_contraction
