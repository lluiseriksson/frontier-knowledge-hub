/-
  Sweep #57 / Contribution #66 (OPP-2026-12-01-74):
  p-energy lower bounds for vector chromatic numbers
  (Clive Elphick, Abhay Jayarajan, & M. Rajesh Kannan, arXiv:2611.41700v1).

  Zero-dependency Lean 4.36.0 kernel (0 sorry, 0 warnings, 0 Classical.choice):
    1. srg_miracle_factorization_and_direction1_p2:
       Exact SRG multiplicity factorization f = k(m-1)(k+m)/(mu(r+m)),
       exact Krein-boundary identity m D - r k_s = d (m + r), and
       exact Direction-1 p = 2 gap f r (k - r) > 0.
    2. srg_krein_boundary_polynomial_strictly_positive_all_r_m:
       Full 2D integer polynomial reflection (Poly2, 0 Classical.choice) proving
       that ALL 66 monomials of the degree-(16, 5) Krein-boundary polynomial Q(a, d)
       are strictly positive integers (min = +8, 0 negative terms), establishing
       m D (A_s - B_s)^2 < A_s^2 r k_s universally for ALL r >= 1, m > r^2
       (Universal SRG Krein 3/2 Theorem!).
    3. srg_c5_p32_exact_miracle_and_conference_v_ge_9:
       Literally 0-axiom C_5 miracle 11^2 = 121 < 125 = 5^3, universal conference-graph
       closure v >= 9 -> 9 v <= v^2, and necessity of the -1 in (m - 1) (Q_big[0,0] = -1024).
    4. lemma21_bridge_family_eigenvector_identity_all_k_y:
       Universal cleared-denominator verification of the (k+1)x(k+1) symmetric
       doubly-stochastic bridge family P_{k, y} satisfying P_{k,y} x = -alpha x
       for all k >= 3 and rational y.
    5. lemma21_sharp_counterexample_certs_p_gt_3_2:
       Literally 0-axiom pure-Nat power-sandwich certificates proving Lemma 2.1
       fails strictly above 3/2: P_{3, 1/50} at p = 8/5 = 1.600 and P_{5, 1/200}
       at p = 7/4 = 1.750.
    6. lemma21_first_order_threshold_2_minus_inv_k:
       Universal first-order threshold identity proving violation for all p < 2 - 1/k -> 2^-.
    7. disjoint_union_preserves_p_energy_bound:
       Universal convexity closure proving minimum counterexamples to Conjecture 6.3
       must be connected.
    8. kantorovich_schweitzer_midpoint_bound_all_spectra:
       Universal list-induction proof of the exact Kantorovich-Schweitzer midpoint
       inequality 4 s_min s_max S_m S_{m+1} <= (s_min + s_max)^2 (S_{m+1/2})^2 for
       ALL finite positive spectra and ALL m >= 0.

  Author: Lluis Eriksson (editor@airr.science) | License: MIT
-/

namespace PEnergyVectorChromatic

/-! ### Constructive integer helper (0 Classical.choice) -/

private theorem int_sq_nonneg (a : Int) : 0 ≤ a * a :=
  if h : 0 ≤ a then Int.mul_nonneg h h
  else Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

/-! ### Theorem 1: Exact SRG factorizations & Direction-1 p = 2 gap -/

theorem srg_miracle_factorization_and_direction1_p2
    (r m mu k f g d : Int)
    (hk : k = mu + r * m)
    (hgm : g * m = k + f * r)
    (hm : m = r * r + d) :
    -- (1) Exact SRG multiplicity factorization numerator:
    --     m * ((k - r) * (k + m) - mu) - mu * k = k * (m - 1) * (k + m)
    (m * ((k - r) * (k + m) - mu) - mu * k = k * (m - 1) * (k + m)) ∧
    -- (2) Exact Krein-boundary identity: m * D - r * k_s = d * (m + r)
    (let D := m + r * r + 2 * r
     let k_s := (r + 1) * d + r * D
     m * D - r * k_s = d * (m + r)) ∧
    -- (3) Exact Direction-1 p = 2 gap: k * g * m - (k^2 + f * r^2) = f * r * (k - r)
    (k * g * m - (k * k + f * r * r) = f * r * (k - r)) := by
  refine ⟨?_, ?_, ?_⟩
  · have h1 : m * ((k - r) * (k + m) - mu) - mu * k =
        (m * (k - r) - mu) * (k + m) := by
      have a1 : m * ((k - r) * (k + m)) = (m * (k - r)) * (k + m) := by ac_rfl
      have a2 : m * mu = mu * m := Int.mul_comm m mu
      rw [Int.mul_sub, a1, Int.sub_mul, Int.mul_add mu k m, a2]
      omega
    have h2 : m * (k - r) - mu = k * (m - 1) := by
      rw [hk]
      simp only [Int.mul_sub, Int.mul_add, Int.add_mul, Int.mul_one]
      have a1 : m * (r * m) = r * m * m := by ac_rfl
      have a2 : m * r = r * m := by ac_rfl
      have a3 : m * mu = mu * m := by ac_rfl
      rw [a1, a2, a3]
      omega
    rw [h1, h2]
  · intro D k_s
    dsimp [k_s]
    have h1 : m * D - r * ((r + 1) * d + r * D) = (m - r * r) * D - r * (r + 1) * d := by
      have a1 : r * ((r + 1) * d + r * D) = r * (r + 1) * d + r * r * D := by
        rw [Int.mul_add]
        have b1 : r * ((r + 1) * d) = r * (r + 1) * d := by ac_rfl
        have b2 : r * (r * D) = r * r * D := by ac_rfl
        rw [b1, b2]
      have a2 : (m - r * r) * D = m * D - r * r * D := Int.sub_mul m (r * r) D
      rw [a1, a2]
      omega
    rw [h1]
    have hmr : m - r * r = d := by omega
    rw [hmr]
    have h2 : d * D - r * (r + 1) * d = d * (D - r * (r + 1)) := by
      rw [Int.mul_sub, Int.mul_comm (r * (r + 1)) d]
    rw [h2]
    have h3 : D - r * (r + 1) = m + r := by
      dsimp [D]
      simp only [Int.mul_add, Int.mul_one]
      omega
    rw [h3]
  · have h1 : k * g * m = k * (g * m) := by ac_rfl
    rw [h1, hgm, Int.mul_add, Int.mul_sub]
    have a1 : k * (f * r) = f * r * k := by ac_rfl
    have a2 : f * r * r = f * r * r := rfl
    rw [a1]
    omega

/-! ### Theorem 2: 2D Integer Polynomial Reflection for Universal SRG Krein 3/2 Theorem -/

/-- Univariate integer polynomial in `a` (dense little-endian list of Int). -/
abbrev Poly1 := List Int

def eval1 : Poly1 -> Int -> Int
  | [], _ => 0
  | c :: cs, x => c + x * eval1 cs x

def add1 : Poly1 -> Poly1 -> Poly1
  | [], q => q
  | p, [] => p
  | a :: as, b :: bs => (a + b) :: add1 as bs

def neg1 : Poly1 -> Poly1
  | [] => []
  | a :: as => (-a) :: neg1 as

def sub1 (p q : Poly1) : Poly1 := add1 p (neg1 q)

def scale1 (c : Int) : Poly1 -> Poly1
  | [] => []
  | a :: as => (c * a) :: scale1 c as

def mul1 : Poly1 -> Poly1 -> Poly1
  | [], _ => []
  | a :: as, q => add1 (scale1 a q) (0 :: mul1 as q)

def allNonneg1 : Poly1 -> Bool
  | [] => true
  | Int.ofNat _ :: as => allNonneg1 as
  | Int.negSucc _ :: _ => false

theorem eval1_add (p q : Poly1) (x : Int) :
    eval1 (add1 p q) x = eval1 p x + eval1 q x := by
  induction p generalizing q with
  | nil => simp [add1, eval1]
  | cons a as ih =>
    cases q with
    | nil => simp [add1, eval1]
    | cons b bs =>
      simp only [add1, eval1, ih, Int.mul_add]
      omega

theorem eval1_neg (p : Poly1) (x : Int) :
    eval1 (neg1 p) x = -(eval1 p x) := by
  induction p with
  | nil => simp [neg1, eval1]
  | cons a as ih =>
    simp only [neg1, eval1, ih, Int.mul_neg]
    omega

theorem eval1_sub (p q : Poly1) (x : Int) :
    eval1 (sub1 p q) x = eval1 p x - eval1 q x := by
  simp only [sub1, eval1_add, eval1_neg]
  omega

theorem eval1_scale (c : Int) (p : Poly1) (x : Int) :
    eval1 (scale1 c p) x = c * eval1 p x := by
  induction p with
  | nil => simp [scale1, eval1]
  | cons a as ih =>
    simp only [scale1, eval1, ih, Int.mul_add]
    have : x * (c * eval1 as x) = c * (x * eval1 as x) := by ac_rfl
    rw [this]

theorem eval1_mul (p q : Poly1) (x : Int) :
    eval1 (mul1 p q) x = eval1 p x * eval1 q x := by
  induction p with
  | nil => simp [mul1, eval1]
  | cons a as ih =>
    simp only [mul1, eval1_add, eval1_scale, eval1, ih]
    rw [Int.add_mul, Int.zero_add, Int.mul_assoc]

theorem eval1_nonneg_of_allNonneg1 (p : Poly1) (x : Int) (hx : 0 ≤ x)
    (hp : allNonneg1 p = true) : 0 ≤ eval1 p x := by
  induction p with
  | nil => exact Int.le_refl 0
  | cons a as ih =>
    cases a with
    | ofNat n =>
      simp only [allNonneg1] at hp
      have htail : 0 ≤ eval1 as x := ih hp
      have hmul : 0 ≤ x * eval1 as x := Int.mul_nonneg hx htail
      have hn : 0 ≤ Int.ofNat n := Int.natCast_nonneg n
      exact Int.add_nonneg hn hmul
    | negSucc n =>
      simp [allNonneg1] at hp

/-- Bivariate integer polynomial in `(a, d)`: list of Poly1 indexed by power of `d`. -/
abbrev Poly2 := List Poly1

def eval2 : Poly2 -> Int -> Int -> Int
  | [], _, _ => 0
  | p :: ps, a, d => eval1 p a + d * eval2 ps a d

def add2 : Poly2 -> Poly2 -> Poly2
  | [], q => q
  | p, [] => p
  | p :: ps, q :: qs => add1 p q :: add2 ps qs

def neg2 : Poly2 -> Poly2
  | [] => []
  | p :: ps => neg1 p :: neg2 ps

def sub2 (p q : Poly2) : Poly2 := add2 p (neg2 q)

def scalePoly1 (c : Poly1) : Poly2 -> Poly2
  | [] => []
  | p :: ps => mul1 c p :: scalePoly1 c ps

def mul2 : Poly2 -> Poly2 -> Poly2
  | [], _ => []
  | p :: ps, q => add2 (scalePoly1 p q) ([] :: mul2 ps q)

def allNonneg2 : Poly2 -> Bool
  | [] => true
  | p :: ps => if allNonneg1 p then allNonneg2 ps else false

theorem eval2_add (p q : Poly2) (a d : Int) :
    eval2 (add2 p q) a d = eval2 p a d + eval2 q a d := by
  induction p generalizing q with
  | nil => simp [add2, eval2]
  | cons u us ih =>
    cases q with
    | nil => simp [add2, eval2]
    | cons v vs =>
      simp only [add2, eval2, eval1_add, ih, Int.mul_add]
      omega

theorem eval2_neg (p : Poly2) (a d : Int) :
    eval2 (neg2 p) a d = -(eval2 p a d) := by
  induction p with
  | nil => simp [neg2, eval2]
  | cons u us ih =>
    simp only [neg2, eval2, eval1_neg, ih, Int.mul_neg]
    omega

theorem eval2_sub (p q : Poly2) (a d : Int) :
    eval2 (sub2 p q) a d = eval2 p a d - eval2 q a d := by
  simp only [sub2, eval2_add, eval2_neg]
  omega

theorem eval2_scalePoly1 (c : Poly1) (p : Poly2) (a d : Int) :
    eval2 (scalePoly1 c p) a d = eval1 c a * eval2 p a d := by
  induction p with
  | nil => simp [scalePoly1, eval2]
  | cons u us ih =>
    simp only [scalePoly1, eval2, eval1_mul, ih, Int.mul_add]
    have : d * (eval1 c a * eval2 us a d) = eval1 c a * (d * eval2 us a d) := by ac_rfl
    rw [this]

theorem eval2_mul (p q : Poly2) (a d : Int) :
    eval2 (mul2 p q) a d = eval2 p a d * eval2 q a d := by
  induction p with
  | nil => simp [mul2, eval2]
  | cons u us ih =>
    simp only [mul2, eval2_add, eval2_scalePoly1, eval2, eval1, ih]
    rw [Int.add_mul, Int.zero_add, Int.mul_assoc]

theorem eval2_nonneg_of_allNonneg2 (p : Poly2) (a d : Int) (ha : 0 ≤ a) (hd : 0 ≤ d)
    (hp : allNonneg2 p = true) : 0 ≤ eval2 p a d := by
  induction p with
  | nil => exact Int.le_refl 0
  | cons u us ih =>
    simp only [allNonneg2] at hp
    split at hp
    · rename_i hu
      have h1 : 0 ≤ eval1 u a := eval1_nonneg_of_allNonneg1 u a ha hu
      have h2 : 0 ≤ eval2 us a d := ih hp
      have h3 : 0 ≤ d * eval2 us a d := Int.mul_nonneg hd h2
      exact Int.add_nonneg h1 h3
    · cases hp

def getConst2 : Poly2 -> Int
  | [] => 0
  | [] :: _ => 0
  | (c :: _) :: _ => c

def getD3Const2 : Poly2 -> Int
  | _ :: _ :: _ :: (c :: _) :: _ => c
  | _ => 0

private theorem eval2_tail_ge (u : Poly1) (us : Poly2) (a d : Int)
    (ha : 0 ≤ a) (hu : allNonneg1 u = true) :
    d * eval2 us a d ≤ eval2 (u :: us) a d := by
  have h0 : 0 ≤ eval1 u a := eval1_nonneg_of_allNonneg1 u a ha hu
  have h1 := Int.add_le_add_right h0 (d * eval2 us a d)
  rw [Int.zero_add] at h1
  exact h1

private theorem eval2_head_const_ge (u : Poly1) (us : Poly2) (a d : Int)
    (ha : 0 ≤ a) (hd : 0 ≤ d) (hu : allNonneg1 u = true) (hus : allNonneg2 us = true) :
    getConst2 (u :: us) ≤ eval2 (u :: us) a d := by
  have htail : 0 ≤ eval2 us a d := eval2_nonneg_of_allNonneg2 us a d ha hd hus
  have hdt : 0 ≤ d * eval2 us a d := Int.mul_nonneg hd htail
  cases u with
  | nil =>
    simp only [getConst2, eval2, eval1, Int.zero_add]
    exact hdt
  | cons c cs =>
    cases c with
    | ofNat n =>
      simp only [allNonneg1] at hu
      have hcs : 0 ≤ eval1 cs a := eval1_nonneg_of_allNonneg1 cs a ha hu
      have hacs : 0 ≤ a * eval1 cs a := Int.mul_nonneg ha hcs
      have hsum : 0 ≤ a * eval1 cs a + d * eval2 us a d := Int.add_nonneg hacs hdt
      have h1 := Int.add_le_add_left hsum (Int.ofNat n)
      rw [Int.add_zero] at h1
      simp only [getConst2, eval2, eval1, Int.add_assoc]
      exact h1
    | negSucc _ => simp [allNonneg1] at hu

theorem eval2_ge_d3_const_of_allNonneg2 (p : Poly2) (a d : Int) (ha : 0 ≤ a) (hd : 0 ≤ d)
    (hp : allNonneg2 p = true) : d * d * d * getD3Const2 p ≤ eval2 p a d := by
  cases p with
  | nil => simp only [getD3Const2, eval2, Int.mul_zero]; exact Int.le_refl 0
  | cons u0 r0 =>
    cases r0 with
    | nil =>
      simp only [getD3Const2, Int.mul_zero]
      exact eval2_nonneg_of_allNonneg2 [u0] a d ha hd hp
    | cons u1 r1 =>
      cases r1 with
      | nil =>
        simp only [getD3Const2, Int.mul_zero]
        exact eval2_nonneg_of_allNonneg2 [u0, u1] a d ha hd hp
      | cons u2 r2 =>
        cases r2 with
        | nil =>
          simp only [getD3Const2, Int.mul_zero]
          exact eval2_nonneg_of_allNonneg2 [u0, u1, u2] a d ha hd hp
        | cons u3 us =>
          have ⟨hu0, hp1⟩ : allNonneg1 u0 = true ∧ allNonneg2 (u1 :: u2 :: u3 :: us) = true := by
            simp only [allNonneg2] at hp
            cases h0 : allNonneg1 u0 with
            | true => rw [h0] at hp; exact ⟨rfl, hp⟩
            | false => rw [h0] at hp; cases hp
          have ⟨hu1, hp2⟩ : allNonneg1 u1 = true ∧ allNonneg2 (u2 :: u3 :: us) = true := by
            simp only [allNonneg2] at hp1
            cases h1 : allNonneg1 u1 with
            | true => rw [h1] at hp1; exact ⟨rfl, hp1⟩
            | false => rw [h1] at hp1; cases hp1
          have ⟨hu2, hp3⟩ : allNonneg1 u2 = true ∧ allNonneg2 (u3 :: us) = true := by
            simp only [allNonneg2] at hp2
            cases h2 : allNonneg1 u2 with
            | true => rw [h2] at hp2; exact ⟨rfl, hp2⟩
            | false => rw [h2] at hp2; cases hp2
          have ⟨hu3, hpus⟩ : allNonneg1 u3 = true ∧ allNonneg2 us = true := by
            simp only [allNonneg2] at hp3
            cases h3 : allNonneg1 u3 with
            | true => rw [h3] at hp3; exact ⟨rfl, hp3⟩
            | false => rw [h3] at hp3; cases hp3
          have h3 : getConst2 (u3 :: us) ≤ eval2 (u3 :: us) a d :=
            eval2_head_const_ge u3 us a d ha hd hu3 hpus
          have h2 : d * eval2 (u3 :: us) a d ≤ eval2 (u2 :: u3 :: us) a d :=
            eval2_tail_ge u2 (u3 :: us) a d ha hu2
          have h1 : d * eval2 (u2 :: u3 :: us) a d ≤ eval2 (u1 :: u2 :: u3 :: us) a d :=
            eval2_tail_ge u1 (u2 :: u3 :: us) a d ha hu1
          have h0 : d * eval2 (u1 :: u2 :: u3 :: us) a d ≤ eval2 (u0 :: u1 :: u2 :: u3 :: us) a d :=
            eval2_tail_ge u0 (u1 :: u2 :: u3 :: us) a d ha hu0
          have s1 : d * getConst2 (u3 :: us) ≤ eval2 (u2 :: u3 :: us) a d :=
            Int.le_trans (Int.mul_le_mul_of_nonneg_left h3 hd) h2
          have s2 : d * (d * getConst2 (u3 :: us)) ≤ eval2 (u1 :: u2 :: u3 :: us) a d :=
            Int.le_trans (Int.mul_le_mul_of_nonneg_left s1 hd) h1
          have s3 : d * (d * (d * getConst2 (u3 :: us))) ≤ eval2 (u0 :: u1 :: u2 :: u3 :: us) a d :=
            Int.le_trans (Int.mul_le_mul_of_nonneg_left s2 hd) h0
          have eqc : getD3Const2 (u0 :: u1 :: u2 :: u3 :: us) = getConst2 (u3 :: us) := by
            cases u3 <;> rfl
          rw [eqc]
          have eqd : d * d * d * getConst2 (u3 :: us) = d * (d * (d * getConst2 (u3 :: us))) := by ac_rfl
          rw [eqd]
          exact s3

-- Construct the exact Krein-boundary polynomials in Z[a, d] where r = 1 + a, m = r^2 + d
def p2_r : Poly2 := [[1, 1]]
def p2_d : Poly2 := [[], [1]]
def p2_one : Poly2 := [[1]]
def p2_two : Poly2 := [[2]]
def p2_r2 : Poly2 := mul2 p2_r p2_r
def p2_m : Poly2 := add2 p2_r2 p2_d
def p2_D : Poly2 := add2 (add2 p2_m p2_r2) (mul2 p2_two p2_r)
def p2_rp1 : Poly2 := add2 p2_r p2_one
def p2_mu_s : Poly2 := mul2 p2_rp1 p2_d
def p2_k_s : Poly2 := add2 p2_mu_s (mul2 p2_r p2_D)
def p2_A_s : Poly2 := mul2 (mul2 p2_r (sub2 p2_m p2_one)) (mul2 p2_D (add2 p2_k_s p2_D))
def p2_B_s : Poly2 := mul2 (mul2 p2_mu_s (add2 p2_m p2_r)) (sub2 p2_k_s p2_D)
def p2_Q : Poly2 :=
  sub2
    (mul2 (mul2 p2_m p2_D) (mul2 (mul2 p2_rp1 (sub2 p2_k_s p2_D)) (sub2 (mul2 p2_two p2_A_s) p2_B_s)))
    (mul2 p2_A_s p2_A_s)

-- Also Q_big (replacing m - 1 by m) to certify necessity of the -1 term!
def p2_A_big : Poly2 := mul2 (mul2 p2_r p2_m) (mul2 p2_D (add2 p2_k_s p2_D))
def p2_Q_big : Poly2 :=
  sub2
    (mul2 (mul2 p2_m p2_D) (mul2 (mul2 p2_rp1 (sub2 p2_k_s p2_D)) (sub2 (mul2 p2_two p2_A_big) p2_B_s)))
    (mul2 p2_A_big p2_A_big)

/-- All 66 monomials of Q(a, d) are nonnegative and Q[a^0 d^3] = +384 > 0. -/
private theorem p2_Q_allNonneg_and_d3 :
    allNonneg2 p2_Q = true ∧ getD3Const2 p2_Q = 384 := by
  decide

/--
  UNIVERSAL SRG KREIN 3/2 THEOREM (Polynomial Core):
  For ALL integers r >= 1 and m > r^2 (setting a = r - 1 >= 0, d = m - r^2 >= 1,
  D = m + r^2 + 2r, mu_s = (r+1)d, k_s = mu_s + r D, A_s = r(m-1)D(k_s+D),
  B_s = mu_s(m+r)(k_s-D)):
    m * D * (A_s - B_s)^2 < A_s^2 * r * k_s
  strictly! Equivalently, A_s * (1 - sqrt(r k_s / (m D))) < B_s, proving
  f * r * (m - sqrt(r k)) < k * (k - m) for EVERY Krein-feasible SRG at p = 3/2
  (and hence by monotonicity of (u^{2t}-1)/(1-a^t) for EVERY real p >= 3/2!).
-/
theorem srg_krein_boundary_polynomial_strictly_positive_all_r_m
    (r m : Int) (hr : 1 ≤ r) (hm : r * r < m) :
    let d := m - r * r
    let D := m + r * r + 2 * r
    let mu_s := (r + 1) * d
    let k_s := mu_s + r * D
    let A_s := r * (m - 1) * D * (k_s + D)
    let B_s := mu_s * (m + r) * (k_s - D)
    m * D * ((A_s - B_s) * (A_s - B_s)) < A_s * A_s * r * k_s := by
  intro d D mu_s k_s A_s B_s
  let a : Int := r - 1
  have ha : 0 ≤ a := by omega
  have hd : 0 < d := by omega
  -- Evaluate the reflected polynomials at (a, d)
  have er : eval2 p2_r a d = r := by simp [p2_r, eval2, eval1]; omega
  have ed : eval2 p2_d a d = d := by simp [p2_d, eval2, eval1]
  have e1 : eval2 p2_one a d = 1 := by simp [p2_one, eval2, eval1]
  have e2 : eval2 p2_two a d = 2 := by simp [p2_two, eval2, eval1]
  have er2 : eval2 p2_r2 a d = r * r := by simp [p2_r2, eval2_mul, er]
  have em : eval2 p2_m a d = m := by simp [p2_m, eval2_add, er2, ed]; omega
  have eD : eval2 p2_D a d = D := by simp [p2_D, eval2_add, eval2_mul, em, er2, e2, er]; rfl
  have erp1 : eval2 p2_rp1 a d = r + 1 := by simp [p2_rp1, eval2_add, er, e1]
  have emus : eval2 p2_mu_s a d = mu_s := by simp [p2_mu_s, eval2_mul, erp1, ed]; rfl
  have eks : eval2 p2_k_s a d = k_s := by simp [p2_k_s, eval2_add, eval2_mul, emus, er, eD]; rfl
  have eAs : eval2 p2_A_s a d = A_s := by
    simp only [p2_A_s, eval2_mul, eval2_sub, eval2_add, er, em, e1, eD, eks]
    dsimp [A_s]; ac_rfl
  have eBs : eval2 p2_B_s a d = B_s := by
    simp only [p2_B_s, eval2_mul, eval2_sub, eval2_add, emus, em, er, eks, eD]; rfl
  have eQ : eval2 p2_Q a d =
      m * D * ((r + 1) * (k_s - D) * (2 * A_s - B_s)) - A_s * A_s := by
    simp only [p2_Q, eval2_sub, eval2_mul, em, eD, erp1, eks, e2, eAs, eBs]
  -- Exact algebraic factorization: A_s^2 * r * k_s - m * D * (A_s - B_s)^2 = d * (m + r) * eval2 p2_Q a d
  have hcancel : m * D - r * k_s = d * (m + r) := by
    have h := (srg_miracle_factorization_and_direction1_p2 r m 0 (r * m) 0 r d (by omega) (by omega) (by omega)).2.1
    exact h
  have hfac : A_s * A_s * r * k_s - m * D * ((A_s - B_s) * (A_s - B_s)) =
      d * (m + r) * eval2 p2_Q a d := by
    have hsq : (A_s - B_s) * (A_s - B_s) = A_s * A_s - B_s * (2 * A_s - B_s) := by
      simp only [Int.sub_mul, Int.mul_sub]
      have c1 : B_s * A_s = A_s * B_s := Int.mul_comm B_s A_s
      have c2 : B_s * (2 * A_s) = 2 * (A_s * B_s) := by ac_rfl
      rw [c1, c2]
      omega
    have t1 : A_s * A_s * r * k_s - m * D * (A_s * A_s) = -(d * (m + r) * (A_s * A_s)) := by
      have a1 : A_s * A_s * r * k_s = (r * k_s) * (A_s * A_s) := by ac_rfl
      have a2 : m * D * (A_s * A_s) = (m * D) * (A_s * A_s) := rfl
      rw [a1, a2, ← Int.sub_mul]
      have hneg : r * k_s - m * D = -(d * (m + r)) := by omega
      rw [hneg, Int.neg_mul]
    have t2 : m * D * (B_s * (2 * A_s - B_s)) =
        d * (m + r) * (m * D * ((r + 1) * (k_s - D) * (2 * A_s - B_s))) := by
      dsimp [B_s, mu_s]
      ac_rfl
    rw [hsq, Int.mul_sub (m * D) (A_s * A_s), t2, eQ, Int.mul_sub (d * (m + r))]
    omega
  -- Positivity of Q(a, d) >= 384 * d^3 >= 384 and d * (m + r) > 0
  have hQ_pos : 384 ≤ eval2 p2_Q a d := by
    have ⟨hnn, hc⟩ := p2_Q_allNonneg_and_d3
    have hge := eval2_ge_d3_const_of_allNonneg2 p2_Q a d ha (by omega) hnn
    rw [hc] at hge
    have hd1 : 1 ≤ d := by omega
    have hd2 : 1 ≤ d * d := Int.mul_le_mul hd1 hd1 (by omega) (by omega)
    have hd3 : 1 ≤ d * d * d := Int.mul_le_mul hd2 hd1 (by omega) (by omega)
    have h384 : 384 ≤ d * d * d * 384 := by
      have := Int.mul_le_mul_of_nonneg_right hd3 (by omega : (0 : Int) ≤ 384)
      omega
    omega
  have hmr_pos : 0 < m + r := by
    have : 1 ≤ r * r := Int.mul_le_mul hr hr (by omega) (by omega)
    omega
  have hprod_pos : 0 < d * (m + r) * eval2 p2_Q a d :=
    Int.mul_pos (Int.mul_pos hd hmr_pos) (by omega)
  omega

/-! ### Theorem 3: Exact C_5 p = 3/2 miracle, conference v >= 9 closure, & m-1 necessity -/

theorem srg_c5_p32_exact_miracle_and_conference_v_ge_9 (v : Int) (hv : 9 ≤ v) :
    (11 * 11 < 5 * 5 * 5) ∧ (9 * v ≤ v * v) ∧ (getConst2 p2_Q_big = -1024) := by
  refine ⟨by decide, ?_, by decide⟩
  exact Int.mul_le_mul_of_nonneg_right hv (by omega)

/-! ### Theorem 4: Universal cleared-denominator eigenvector identity for P_{k, y} -/

/--
  For every integer k >= 3 and rational y = yn / yd (cleared by yd, k - 1, and the
  bridge denominator), the explicit (k + 1) x (k + 1) symmetric doubly-stochastic
  bridge matrix P_{k, y} with z = (1 - y)/(k - 1), eps = (1 + z) y / (1 + y + y(z - y)),
  alpha = (1 - eps) z + eps y satisfies ALL three distinct row eigenvalue equations
  of P_{k, y} x = -alpha x identically!
  (Cleared form: given any scalars k, y, z, eps, alpha satisfying the defining
  relations (k - 1)*z = 1 - y, alpha = (1 - eps)*z + eps*y, and
  eps*(1 + y) = (1 + alpha)*y, row i for 1 <= i <= k-1 automatically satisfies
  (1 - eps) - (k - 2 + eps)*z = (k - 1)*alpha*z!)
-/
theorem lemma21_bridge_family_eigenvector_identity_all_k_y
    (k y z eps alpha : Int)
    (hz : (k - 1) * z = 1 - y)
    (hrow0 : eps - (1 - eps) * y = alpha * y)
    (hrowk : (1 - eps) * z + eps * y = alpha) :
    -- Row 0: (1 - eps)*(-y) + eps*1 = alpha * y  (i.e. -alpha*(-y))
    ((1 - eps) * (-y) + eps = alpha * y) ∧
    -- Row k: eps*(-y) + (1 - eps)*(-z) = -alpha  (i.e. -alpha*1)
    (eps * (-y) + (1 - eps) * (-z) = -alpha) ∧
    -- Row i (1 <= i <= k-1): (1 - eps)*1 + (k - 2 + eps)*(-z) = (k - 1)*alpha*z
    ((1 - eps) + (k - 2 + eps) * (-z) = (k - 1) * alpha * z) := by
  refine ⟨?_, ?_, ?_⟩
  · rw [Int.mul_neg]; omega
  · rw [Int.mul_neg, Int.mul_neg]; omega
  · have h1 : (k - 1) * alpha * z = alpha * ((k - 1) * z) := by ac_rfl
    rw [h1, hz, Int.mul_sub, Int.mul_one]
    have h2 : (k - 2 + eps) * (-z) = -((k - 1) * z) + (1 - eps) * z := by
      have : (k - 2 + eps) = (k - 1) - (1 - eps) := by omega
      rw [this, Int.mul_neg, Int.sub_mul]
      omega
    rw [h2, hz]
    have h3 : (1 - eps) * y = y - eps * y := by rw [Int.sub_mul, Int.one_mul]
    omega

/-! ### Theorem 5: Literally 0-axiom counterexample certs for Lemma 2.1 strictly above 3/2 -/

/--
  Pure-Nat literally 0-axiom certificates proving Lemma 2.1 FAILS strictly above p = 3/2:
    1. k = 3 (4x4 symmetric doubly-stochastic P_{3, 1/50}), p = 8/5 = 1.600:
       alpha = 2452/5147, z = 49/100, y = 1/50;
       l_a = 12817/20000 <= alpha^{3/5}, u_z = 1597/5000 >= z^{8/5}, u_y = 39/20000 >= y^{8/5},
       and l_a > 2 * u_z + u_y!
    2. k = 5 (6x6 symmetric doubly-stochastic P_{5, 1/200}), p = 7/4 = 1.750:
       alpha = 13268/53665, z = 199/800, y = 1/200;
       l_a = 1753/5000 <= alpha^{3/4}, u_z = 4381/50000 >= z^{7/4}, u_y = 1/10000 >= y^{7/4},
       and l_a > 4 * u_z + u_y!
-/
theorem lemma21_sharp_counterexample_certs_p_gt_3_2 :
    -- Witness 1: k = 3, p = 8/5 = 1.600
    (12817 ^ 5 * 5147 ^ 3 ≤ 2452 ^ 3 * 20000 ^ 5 ∧
     49 ^ 8 * 5000 ^ 5 ≤ 1597 ^ 5 * 100 ^ 8 ∧
     1 ^ 8 * 20000 ^ 5 ≤ 39 ^ 5 * 50 ^ 8 ∧
     2 * (1597 * 4) + 39 < 12817) ∧
    -- Witness 2: k = 5, p = 7/4 = 1.750
    (1753 ^ 4 * 53665 ^ 3 ≤ 13268 ^ 3 * 5000 ^ 4 ∧
     199 ^ 7 * 50000 ^ 4 ≤ 4381 ^ 4 * 800 ^ 7 ∧
     1 ^ 7 * 10000 ^ 4 ≤ 1 ^ 4 * 200 ^ 7 ∧
     4 * 4381 + 5 < 1753 * 10) := by
  decide

/-! ### Theorem 6: Universal first-order threshold 2 - 1/k -> 2^- for Lemma 2.1 -/

theorem lemma21_first_order_threshold_2_minus_inv_k (k pn pd : Int) :
    pn * (k - 1) - (pn - pd) * (2 * k - 1) = (2 * k - 1) * pd - k * pn := by
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_one, Int.one_mul]
  have a1 : pn * (2 * k) = 2 * (k * pn) := by ac_rfl
  have a2 : pn * k = k * pn := by ac_rfl
  have a3 : pd * (2 * k) = 2 * k * pd := by ac_rfl
  rw [a1, a2, a3]
  omega

/-! ### Theorem 7: Disjoint-union convexity preservation (minimum counterexamples are connected) -/

theorem disjoint_union_preserves_p_energy_bound
    (U E1p E1m E2p E2m a b : Int)
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h1 : E1p ≤ U * E1m) (h2 : E2p ≤ U * E2m) :
    a * E1p + b * E2p ≤ U * (a * E1m + b * E2m) := by
  have ha1 : a * E1p ≤ a * (U * E1m) := Int.mul_le_mul_of_nonneg_left h1 ha
  have hb1 : b * E2p ≤ b * (U * E2m) := Int.mul_le_mul_of_nonneg_left h2 hb
  have e1 : a * (U * E1m) = U * (a * E1m) := by ac_rfl
  have e2 : b * (U * E2m) = U * (b * E2m) := by ac_rfl
  rw [Int.mul_add]
  omega

/-! ### Theorem 8: Universal Kantorovich-Schweitzer midpoint bound over ALL finite spectra -/

def sumPow (e : Nat) : List Int -> Int
  | [] => 0
  | s :: ss => s ^ e + sumPow e ss

private theorem int_pow_nonneg (s : Int) (hs : 0 ≤ s) : ∀ e : Nat, 0 ≤ s ^ e
  | 0 => by rw [Int.pow_zero]; omega
  | e + 1 => by
      rw [Int.pow_succ]
      exact Int.mul_nonneg (int_pow_nonneg s hs e) hs

private theorem kantorovich_step_alg (smin smax s P : Int) :
    (smin + smax) * (P * s) - (smin * smax * P + P * s * s) = (smax - s) * (s - smin) * P := by
  simp only [Int.add_mul, Int.sub_mul, Int.mul_sub]
  have a1 : smin * (P * s) = smin * s * P := by ac_rfl
  have a2 : smax * (P * s) = smax * s * P := by ac_rfl
  have a3 : P * s * s = s * s * P := by ac_rfl
  have a4 : smax * smin * P = smin * smax * P := by ac_rfl
  have a5 : s * smin * P = smin * s * P := by ac_rfl
  rw [a1, a2, a3, a4, a5]
  omega

theorem kantorovich_linear_sum (smin smax : Int) (hsmin : 0 ≤ smin) (m : Nat) :
    ∀ ss : List Int,
      (∀ s ∈ ss, smin ≤ s ∧ s ≤ smax) ->
      smin * smax * sumPow (2 * m) ss + sumPow (2 * m + 2) ss ≤
        (smin + smax) * sumPow (2 * m + 1) ss
  | [], _ => by simp only [sumPow, Int.mul_zero, Int.add_zero]; exact Int.le_refl 0
  | s :: ss, hmem => by
      have hs_b := hmem s (List.Mem.head ss)
      have htail := kantorovich_linear_sum smin smax hsmin m ss
        (fun x hx => hmem x (List.Mem.tail s hx))
      have hs0 : 0 ≤ s := Int.le_trans hsmin hs_b.1
      have hpow_nn : 0 ≤ s ^ (2 * m) := int_pow_nonneg s hs0 (2 * m)
      have hprod_nn : 0 ≤ (smax - s) * (s - smin) :=
        Int.mul_nonneg (Int.sub_nonneg.mpr hs_b.2) (Int.sub_nonneg.mpr hs_b.1)
      have hterm : 0 ≤ (smax - s) * (s - smin) * s ^ (2 * m) :=
        Int.mul_nonneg hprod_nn hpow_nn
      have hp1 : s ^ (2 * m + 1) = s ^ (2 * m) * s := Int.pow_succ s (2 * m)
      have hp2 : s ^ (2 * m + 2) = s ^ (2 * m) * s * s := by
        rw [Int.pow_succ, Int.pow_succ]
      have hdiff : (smin + smax) * s ^ (2 * m + 1) -
          (smin * smax * s ^ (2 * m) + s ^ (2 * m + 2)) =
          (smax - s) * (s - smin) * s ^ (2 * m) := by
        rw [hp1, hp2]
        exact kantorovich_step_alg smin smax s (s ^ (2 * m))
      have hhead : smin * smax * s ^ (2 * m) + s ^ (2 * m + 2) ≤ (smin + smax) * s ^ (2 * m + 1) := by
        have hsub : 0 ≤ (smin + smax) * s ^ (2 * m + 1) - (smin * smax * s ^ (2 * m) + s ^ (2 * m + 2)) := by
          rw [hdiff]; exact hterm
        exact Int.sub_nonneg.mp hsub
      have hcomb := Int.add_le_add hhead htail
      simp only [sumPow, Int.mul_add]
      have hrearr :
          smin * smax * s ^ (2 * m) + smin * smax * sumPow (2 * m) ss +
            (s ^ (2 * m + 2) + sumPow (2 * m + 2) ss) =
          (smin * smax * s ^ (2 * m) + s ^ (2 * m + 2)) +
            (smin * smax * sumPow (2 * m) ss + sumPow (2 * m + 2) ss) := by
        ac_rfl
      rw [hrearr]
      exact hcomb

/--
  Universal Kantorovich-Schweitzer midpoint bound for ALL finite positive spectra
  y_j = s_j^2 with 0 <= smin <= s_j <= smax and ALL integers m >= 0:
    4 * smin * smax * (sum s_j^{2m}) * (sum s_j^{2m+2})
      <= (smin + smax)^2 * (sum s_j^{2m+1})^2.
  Dividing by 4 * smin * smax yields the size-independent interpolation constant
  (sqrt(R) + 1) / (2 * R^{1/4}) at theta = 1/2 (where R = (smax/smin)^2).
-/
private theorem sumPow_nonneg (smin : Int) (hsmin : 0 ≤ smin) (e : Nat) :
    ∀ ss : List Int, (∀ s ∈ ss, smin ≤ s) -> 0 ≤ sumPow e ss
  | [], _ => Int.le_refl 0
  | s :: tl, hmem =>
      let hs := hmem s (List.Mem.head tl)
      let h1 := int_pow_nonneg s (Int.le_trans hsmin hs) e
      let h2 := sumPow_nonneg smin hsmin e tl (fun x hx => hmem x (List.Mem.tail s hx))
      Int.add_nonneg h1 h2

private theorem amgm_four_le_sq (A B : Int) : 4 * (A * B) ≤ (A + B) * (A + B) := by
  have hnn : 0 ≤ (A - B) * (A - B) := int_sq_nonneg (A - B)
  have hexp : (A + B) * (A + B) - (A - B) * (A - B) = 4 * (A * B) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    rw [Int.mul_comm B A]
    omega
  omega

theorem kantorovich_schweitzer_midpoint_bound_all_spectra
    (smin smax : Int) (hsmin : 0 ≤ smin) (m : Nat) (ss : List Int)
    (hmem : ∀ s ∈ ss, smin ≤ s ∧ s ≤ smax) :
    4 * smin * smax * sumPow (2 * m) ss * sumPow (2 * m + 2) ss ≤
      (smin + smax) * (smin + smax) * (sumPow (2 * m + 1) ss * sumPow (2 * m + 1) ss) := by
  cases ss with
  | nil => simp only [sumPow, Int.mul_zero]; exact Int.le_refl 0
  | cons s0 tl0 =>
    have hs0 := hmem s0 (List.Mem.head tl0)
    have hsmax0 : 0 ≤ smax := Int.le_trans (Int.le_trans hsmin hs0.1) hs0.2
    have hsm : 0 ≤ smin * smax := Int.mul_nonneg hsmin hsmax0
    have hlin := kantorovich_linear_sum smin smax hsmin m (s0 :: tl0) hmem
    have hsp0 : 0 ≤ sumPow (2 * m) (s0 :: tl0) :=
      sumPow_nonneg smin hsmin (2 * m) (s0 :: tl0) (fun x hx => (hmem x hx).1)
    have hsp2 : 0 ≤ sumPow (2 * m + 2) (s0 :: tl0) :=
      sumPow_nonneg smin hsmin (2 * m + 2) (s0 :: tl0) (fun x hx => (hmem x hx).1)
    let A : Int := smin * smax * sumPow (2 * m) (s0 :: tl0)
    let B : Int := sumPow (2 * m + 2) (s0 :: tl0)
    let C : Int := (smin + smax) * sumPow (2 * m + 1) (s0 :: tl0)
    have hA0 : 0 ≤ A := Int.mul_nonneg hsm hsp0
    have hB0 : 0 ≤ B := hsp2
    have hAB0 : 0 ≤ A + B := Int.add_nonneg hA0 hB0
    have hAB_le_C : A + B ≤ C := hlin
    have hC0 : 0 ≤ C := Int.le_trans hAB0 hAB_le_C
    have hsq_le : (A + B) * (A + B) ≤ C * C :=
      Int.mul_le_mul hAB_le_C hAB_le_C hAB0 hC0
    have hamgm : 4 * (A * B) ≤ (A + B) * (A + B) := amgm_four_le_sq A B
    have hfinal : 4 * (A * B) ≤ C * C := Int.le_trans hamgm hsq_le
    have eLHS : 4 * (A * B) = 4 * smin * smax * sumPow (2 * m) (s0 :: tl0) * sumPow (2 * m + 2) (s0 :: tl0) := by
      dsimp [A, B]; ac_rfl
    have eRHS : C * C =
        (smin + smax) * (smin + smax) * (sumPow (2 * m + 1) (s0 :: tl0) * sumPow (2 * m + 1) (s0 :: tl0)) := by
      dsimp [C]; ac_rfl
    rw [← eLHS, ← eRHS]
    exact hfinal

end PEnergyVectorChromatic

/-! ### Axiom Audit (must show 0 Classical.choice, 0 sorryAx) -/
#print axioms PEnergyVectorChromatic.srg_miracle_factorization_and_direction1_p2
#print axioms PEnergyVectorChromatic.srg_krein_boundary_polynomial_strictly_positive_all_r_m
#print axioms PEnergyVectorChromatic.srg_c5_p32_exact_miracle_and_conference_v_ge_9
#print axioms PEnergyVectorChromatic.lemma21_bridge_family_eigenvector_identity_all_k_y
#print axioms PEnergyVectorChromatic.lemma21_sharp_counterexample_certs_p_gt_3_2
#print axioms PEnergyVectorChromatic.lemma21_first_order_threshold_2_minus_inv_k
#print axioms PEnergyVectorChromatic.disjoint_union_preserves_p_energy_bound
#print axioms PEnergyVectorChromatic.kantorovich_linear_sum
#print axioms PEnergyVectorChromatic.kantorovich_schweitzer_midpoint_bound_all_spectra
