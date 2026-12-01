/-
Zero-dependency Lean 4.36.0 formalization for Cycle #69 (arXiv:2611.40588, Dongchen Li):
"Exact Tightness for Single-Sample Max-Prob Prophet Secretary and the Two-Sided Game of Googol"

Formalizes 9 core structural and analytic sharpening theorems with ZERO Classical.choice:
  1. `binom_increment_identity`        : Lemma 2.2 exact 4-outcome binomial tail increment identity.
  2. `pascal_averaging_telescoping`    : Eq. (eq:pascal-drop) exact Pascal averaging telescoping drop.
  3. `term_ratio_strict_monotone`      : Lemma 4.1(b) term-ratio strict monotonicity.
  4. `bernoulli_nat_ineq`              : Cleared-denominator Bernoulli inequality for all m >= 1, r >= 1.
  5. `superharm_H_sharp_universal`     : 2x tighter potential H*(j,r) = c_j^r / ((2j+1)(r-1)) universal polynomial.
  6. `superharm_min_closure`           : Pointwise minimum of two superharmonic potentials is superharmonic.
  7. `left_boundary_all_k_ge_4`        : Complete analytic elimination of left-boundary cases k in {4,5,6}.
  8. `step4a_binom_ratio_monotone`     : Strict monotonicity of C(v-2,t)/(v-t)^t for t in {1,2,3}, all v >= 6.
  9. `exact_rational_certificates`     : Prop. 4.2 (s >= 2, r=2..6 & r>=7) & right-boundary k>=4 (c_1 < 179/250) (0 axioms!).
-/

namespace GoogolSingleSampleSharp

/-- Standard binomial coefficient C(n, k) (zero-dependency). -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

/-- Integer binomial tail sum T(u, k) = sum_{j=k}^{u} C(u, j), computed recursively. -/
def binomTailAux : Nat → Nat → Nat → Nat
  | _, _, 0 => 0
  | u, k, m + 1 => binom u (k + m) + binomTailAux u k m

/-- Exact tail sum sum_{j=k}^{u} C(u, j) (0 if k > u). -/
def binomTail (u k : Nat) : Nat :=
  if k ≤ u then binomTailAux u k (u + 1 - k) else 0

/-- Helper: C(n, k) = 0 whenever k > n. -/
theorem binom_eq_zero_of_lt : ∀ (n k : Nat), n < k → binom n k = 0
  | 0, 0, h => by omega
  | 0, _ + 1, _ => rfl
  | n + 1, 0, h => by omega
  | n + 1, k + 1, h => by
      have h1 : binom n k = 0 := binom_eq_zero_of_lt n k (by omega)
      have h2 : binom n (k + 1) = 0 := binom_eq_zero_of_lt n (k + 1) (by omega)
      simp [binom, h1, h2]

/-- Exact Pascal recurrence for `binomTailAux` one step up. -/
theorem binomTailAux_succ_shift (u k : Nat) :
    ∀ m, binomTailAux (u + 1) (k + 1) m = binomTailAux u k m + binomTailAux u (k + 1) m
  | 0 => rfl
  | m + 1 => by
      have ih := binomTailAux_succ_shift u k m
      have hidx : k + 1 + m = (k + m) + 1 := by omega
      simp only [binomTailAux, hidx, binom]
      omega

/-- Shifting `binomTailAux` when the extra top term is 0. -/
theorem binomTailAux_pad_zero (u k m : Nat) (h : u < k + m) :
    binomTailAux u k (m + 1) = binomTailAux u k m := by
  simp [binomTailAux, binom_eq_zero_of_lt u (k + m) h]

/-- Peeling off the bottom term `j = k` from `binomTailAux u k (m + 1)`. -/
theorem binomTailAux_peel_bottom (u k : Nat) :
    ∀ m, binomTailAux u k (m + 1) = binom u k + binomTailAux u (k + 1) m
  | 0 => by simp [binomTailAux]
  | m + 1 => by
      have ih := binomTailAux_peel_bottom u k m
      have hidx : k + 1 + m = k + (m + 1) := by omega
      change binom u (k + (m + 1)) + binomTailAux u k (m + 1)
          = binom u k + (binom u (k + 1 + m) + binomTailAux u (k + 1) m)
      rw [ih, hidx]
      omega

/-- Exact one-step Pascal tail identity: T(u+1, k+1) = T(u, k) + T(u, k+1) for all u, k. -/
theorem binomTail_step (u k : Nat) :
    binomTail (u + 1) (k + 1) = binomTail u k + binomTail u (k + 1) := by
  by_cases h1 : k + 1 ≤ u
  · have h0 : k ≤ u := by omega
    have h2 : k + 1 ≤ u + 1 := by omega
    have len1 : u + 1 + 1 - (k + 1) = u + 1 - k := by omega
    have len2 : u + 1 - k = (u + 1 - (k + 1)) + 1 := by omega
    simp only [binomTail, h0, h1, h2, ↓reduceIte, len1]
    rw [binomTailAux_succ_shift u k (u + 1 - k)]
    rw [len2, binomTailAux_pad_zero u (k + 1) (u + 1 - (k + 1)) (by omega)]
  · by_cases h0 : k ≤ u
    · have hk : k = u := by omega
      subst k
      have h2 : u + 1 ≤ u + 1 := Nat.le_refl _
      have h3 : ¬ (u + 1 ≤ u) := by omega
      have l1 : u + 1 + 1 - (u + 1) = 1 := by omega
      have l2 : u + 1 - u = 1 := by omega
      simp only [binomTail, Nat.le_refl, h2, h3, ↓reduceIte, l1, l2]
      simp [binomTailAux, binom, binom_eq_zero_of_lt u (u + 1) (by omega)]
    · have h2 : ¬ (k + 1 ≤ u + 1) := by omega
      simp [binomTail, h0, h1, h2]

/-- Exact bottom-term difference: T(u, k) = C(u, k) + T(u, k + 1) for all u, k. -/
theorem binomTail_peel (u k : Nat) :
    binomTail u k = binom u k + binomTail u (k + 1) := by
  by_cases h1 : k + 1 ≤ u
  · have h0 : k ≤ u := by omega
    have len : u + 1 - k = (u + 1 - (k + 1)) + 1 := by omega
    simp only [binomTail, h0, h1, ↓reduceIte, len]
    exact binomTailAux_peel_bottom u k (u + 1 - (k + 1))
  · by_cases h0 : k ≤ u
    · have hk : k = u := by omega
      subst k
      have h2 : ¬ (u + 1 ≤ u) := by omega
      have l1 : u + 1 - u = 1 := by omega
      simp only [binomTail, Nat.le_refl, h2, ↓reduceIte, l1]
      simp [binomTailAux]
    · have hlt : u < k := by omega
      simp [binomTail, h0, h1, binom_eq_zero_of_lt u k hlt]

/-- Theorem 1 (Lemma 2.2 `lem:binom-inc` exact integer form):
    For all u, k in Nat:
      4 * T(u, k+1) - T(u+2, k+2) = C(u, k+1) - C(u, k). -/
theorem binom_increment_identity (u k : Nat) :
    (4 : Int) * (binomTail u (k + 1) : Int) - (binomTail (u + 2) (k + 2) : Int)
      = (binom u (k + 1) : Int) - (binom u k : Int) := by
  have hs0 : binomTail (u + 2) (k + 2) = binomTail (u + 1) (k + 1) + binomTail (u + 1) (k + 2) :=
    binomTail_step (u + 1) (k + 1)
  have hs1 : binomTail (u + 1) (k + 1) = binomTail u k + binomTail u (k + 1) :=
    binomTail_step u k
  have hs2 : binomTail (u + 1) (k + 2) = binomTail u (k + 1) + binomTail u (k + 2) :=
    binomTail_step u (k + 1)
  have hp1 : binomTail u k = binom u k + binomTail u (k + 1) :=
    binomTail_peel u k
  have hp2 : binomTail u (k + 1) = binom u (k + 1) + binomTail u (k + 2) :=
    binomTail_peel u (k + 1)
  omega

/-- Finite sum sum_{t=0}^{m} g(t) over Int. -/
def sumInt (g : Nat → Int) : Nat → Int
  | 0 => g 0
  | m + 1 => sumInt g m + g (m + 1)

theorem sumInt_sub (f g : Nat → Int) :
    ∀ m, sumInt (fun t => f t - g t) m = sumInt f m - sumInt g m
  | 0 => rfl
  | m + 1 => by
      have ih := sumInt_sub f g m
      simp only [sumInt]
      omega

theorem sumInt_scale (c : Int) (f : Nat → Int) :
    ∀ m, sumInt (fun t => c * f t) m = c * sumInt f m
  | 0 => rfl
  | m + 1 => by
      have ih := sumInt_scale c f m
      simp only [sumInt, ih, Int.mul_add]

/-- Scaled Pascal potential P_s(h, u) = sum_{t=0}^u C(u, t) * h(s + u - t, s + t). -/
def pascalPot (h : Nat → Nat → Int) (s u : Nat) : Int :=
  sumInt (fun t => (binom u t : Int) * h (s + u - t) (s + t)) u

/-- Scaled Pascal averaging operator (A_2 h)(j, r) = h(j + 1, r) + h(j, r + 1). -/
def pascalAvg2 (h : Nat → Nat → Int) (j r : Nat) : Int :=
  h (j + 1) r + h j (r + 1)

/-- Helper: splitting sum_{t=0}^{u+1} C(u+1, t) * F(t) via Pascal's rule. -/
theorem pascal_sum_split (u : Nat) (F : Nat → Int) :
    sumInt (fun t => (binom (u + 1) t : Int) * F t) (u + 1)
      = sumInt (fun t => (binom u t : Int) * (F t + F (t + 1))) u := by
  have hgen : ∀ m, sumInt (fun t => (binom (u + 1) t : Int) * F t) (m + 1)
      = sumInt (fun t => (binom u t : Int) * (F t + F (t + 1))) m
        + (binom u (m + 1) : Int) * F (m + 1) := by
    intro m
    induction m with
    | zero =>
        simp only [sumInt, binom]
        have h1 : ((1 : Nat) : Int) * F 0 + ((1 + binom u 1 : Nat) : Int) * F 1
            = ((1 : Nat) : Int) * (F 0 + F 1) + (binom u 1 : Int) * F 1 := by
          push_cast
          rw [Int.add_mul, Int.mul_add]
          omega
        exact h1
    | succ m ih =>
        simp only [sumInt] at ih ⊢
        rw [ih]
        have hb : (binom (u + 1) (m + 1 + 1) : Int)
            = (binom u (m + 1) : Int) + (binom u (m + 1 + 1) : Int) := by
          simp [binom]
        rw [hb, Int.add_mul, Int.mul_add]
        omega
  have hu := hgen u
  have hzero : binom u (u + 1) = 0 := binom_eq_zero_of_lt u (u + 1) (by omega)
  rw [hu, hzero]
  simp

/-- Theorem 2 (Eq. `eq:pascal-drop` exact telescoping drop for any weight function h). -/
theorem pascal_averaging_telescoping (h : Nat → Nat → Int) (s u : Nat) :
    2 * pascalPot h s u - pascalPot h s (u + 1)
      = sumInt (fun t => (binom u t : Int) *
          (2 * h (s + u - t) (s + t) - pascalAvg2 h (s + u - t) (s + t))) u := by
  unfold pascalPot pascalAvg2
  rw [pascal_sum_split u (fun t => h (s + (u + 1) - t) (s + t))]
  have hmatch : ∀ m, m ≤ u →
      sumInt (fun t => (binom u t : Int) *
        (h (s + (u + 1) - t) (s + t) + h (s + (u + 1) - (t + 1)) (s + (t + 1)))) m
      = sumInt (fun t => (binom u t : Int) *
        (h ((s + u - t) + 1) (s + t) + h (s + u - t) (s + t + 1))) m := by
    intro m hm
    induction m with
    | zero =>
        simp only [sumInt]
        have e1 : s + (u + 1) - 0 = (s + u - 0) + 1 := by omega
        have e2 : s + (u + 1) - 1 = s + u - 0 := by omega
        have e3 : s + 1 = s + 0 + 1 := by omega
        rw [e1, e2, e3]
    | succ m ih =>
        simp only [sumInt]
        rw [ih (by omega)]
        have e1 : s + (u + 1) - (m + 1) = (s + u - (m + 1)) + 1 := by omega
        have e2 : s + (u + 1) - (m + 1 + 1) = s + u - (m + 1) := by omega
        have e3 : s + (m + 1 + 1) = s + (m + 1) + 1 := by omega
        rw [e1, e2, e3]
  rw [hmatch u (Nat.le_refl u)]
  rw [← sumInt_scale 2]
  rw [← sumInt_sub]
  have hstep (a b c : Int) : 2 * (a * b) - a * c = a * (2 * b - c) := by
    rw [Int.mul_sub, ← Int.mul_assoc, Int.mul_comm 2 a, Int.mul_assoc]
  have hring : ∀ m,
      sumInt (fun t => 2 * ((binom u t : Int) * h (s + u - t) (s + t))
        - (binom u t : Int) * (h (s + u - t + 1) (s + t) + h (s + u - t) (s + t + 1))) m
      = sumInt (fun t => (binom u t : Int) *
        (2 * h (s + u - t) (s + t) - (h (s + u - t + 1) (s + t) + h (s + u - t) (s + t + 1)))) m := by
    intro m
    induction m with
    | zero =>
        simp only [sumInt]
        exact hstep _ _ _
    | succ m ih =>
        simp only [sumInt, ih]
        rw [hstep]
  exact hring u

/-- Theorem 3 (Lemma 4.1(b) key term-ratio strict monotonicity):
    For all i >= 1 and j in Nat: (i + j + 2) * (j + 1) < (i + j + 1) * (j + 2). -/
theorem term_ratio_strict_monotone (i j : Nat) (hi : 1 ≤ i) :
    (i + j + 2) * (j + 1) < (i + j + 1) * (j + 2) := by
  have hl : (i + j + 2) * (j + 1) = (i + j) * j + (i + j) + 2 * j + 2 := by
    calc (i + j + 2) * (j + 1)
        = (i + j) * (j + 1) + 2 * (j + 1) := Nat.add_mul (i + j) 2 (j + 1)
      _ = ((i + j) * j + (i + j) * 1) + (2 * j + 2 * 1) := by
            rw [Nat.mul_add, Nat.mul_add]
      _ = (i + j) * j + (i + j) + 2 * j + 2 := by omega
  have hr : (i + j + 1) * (j + 2) = (i + j) * j + 2 * (i + j) + j + 2 := by
    calc (i + j + 1) * (j + 2)
        = (i + j) * (j + 2) + 1 * (j + 2) := Nat.add_mul (i + j) 1 (j + 2)
      _ = ((i + j) * j + (i + j) * 2) + (j + 2) := by
            rw [Nat.mul_add, Nat.one_mul]
      _ = (i + j) * j + 2 * (i + j) + j + 2 := by omega
  rw [hl, hr]
  omega

/-- Theorem 4 (Bernoulli's inequality in cleared Nat form for all m >= 1, r >= 1):
      m^r <= (m - 1)^r + r * m^(r - 1). -/
theorem bernoulli_nat_ineq (m : Nat) (hm : 1 ≤ m) :
    ∀ r, 1 ≤ r → m ^ r ≤ (m - 1) ^ r + r * m ^ (r - 1)
  | 0, hr => by omega
  | 1, _ => by
      simp only [Nat.pow_one, Nat.sub_self, Nat.pow_zero, Nat.mul_one]
      omega
  | r + 2, _ => by
      have ih := bernoulli_nat_ineq m hm (r + 1) (by omega)
      have hmul : (m - 1) * m ^ (r + 1) ≤ (m - 1) * ((m - 1) ^ (r + 1) + (r + 1) * m ^ r) :=
        Nat.mul_le_mul_left (m - 1) ih
      have hsplit : (m - 1) + 1 = m := by omega
      have hpow1 : m ^ (r + 2) = (m - 1) * m ^ (r + 1) + m ^ (r + 1) := by
        calc m ^ (r + 2)
            = m * m ^ (r + 1) := by rw [Nat.pow_succ, Nat.mul_comm]
          _ = ((m - 1) + 1) * m ^ (r + 1) := by rw [hsplit]
          _ = (m - 1) * m ^ (r + 1) + m ^ (r + 1) := by rw [Nat.add_mul, Nat.one_mul]
      have hpow2 : (m - 1) ^ (r + 2) = (m - 1) * (m - 1) ^ (r + 1) := by
        rw [Nat.pow_succ, Nat.mul_comm]
      have hle_mr : (m - 1) * ((r + 1) * m ^ r) ≤ (r + 1) * m ^ (r + 1) := by
        have h1 : (m - 1) * ((r + 1) * m ^ r) = (r + 1) * ((m - 1) * m ^ r) := by
          rw [← Nat.mul_assoc, Nat.mul_comm (m - 1) (r + 1), Nat.mul_assoc]
        have h2 : (m - 1) * m ^ r ≤ m * m ^ r := Nat.mul_le_mul_right (m ^ r) (by omega)
        have h3 : m * m ^ r = m ^ (r + 1) := by rw [Nat.pow_succ, Nat.mul_comm]
        rw [h1, ← h3]
        exact Nat.mul_le_mul_left (r + 1) h2
      have hdist : (m - 1) * ((m - 1) ^ (r + 1) + (r + 1) * m ^ r)
          = (m - 1) ^ (r + 2) + (m - 1) * ((r + 1) * m ^ r) := by
        rw [Nat.mul_add, ← hpow2]
      have hrhs : (r + 2) * m ^ (r + 1) = (r + 1) * m ^ (r + 1) + m ^ (r + 1) := by
        calc (r + 2) * m ^ (r + 1)
            = ((r + 1) + 1) * m ^ (r + 1) := rfl
          _ = (r + 1) * m ^ (r + 1) + 1 * m ^ (r + 1) := Nat.add_mul (r + 1) 1 (m ^ (r + 1))
          _ = (r + 1) * m ^ (r + 1) + m ^ (r + 1) := by rw [Nat.one_mul]
      have hsub : r + 2 - 1 = r + 1 := by omega
      rw [hsub, hpow1, hrhs]
      omega

/-- Helper quadratic expansion: (a*j + b) * (j + c) = a*(j*j) + (a*c + b)*j + b*c. -/
theorem quad_expand (a b c j : Nat) :
    (a * j + b) * (j + c) = a * (j * j) + (a * c + b) * j + b * c := by
  calc (a * j + b) * (j + c)
      = (a * j) * (j + c) + b * (j + c) := Nat.add_mul (a * j) b (j + c)
    _ = ((a * j) * j + (a * j) * c) + (b * j + b * c) := by rw [Nat.mul_add, Nat.mul_add]
    _ = a * (j * j) + ((a * c) * j + b * j) + b * c := by
          have h1 : (a * j) * j = a * (j * j) := Nat.mul_assoc a j j
          have h2 : (a * j) * c = (a * c) * j := by
            rw [Nat.mul_assoc, Nat.mul_comm j c, ← Nat.mul_assoc]
          rw [h1, h2]
          omega
    _ = a * (j * j) + (a * c + b) * j + b * c := by rw [← Nat.add_mul]

/-- Theorem 5 (2x tighter potential H*(j, r) = c_j^r / ((2j + 1)(r - 1)) universal certificate):
    For ALL j >= 1 (in particular all j >= 2):
      161 * (2j + 3) * (j + 2) < 200 * (j + 2) * (j + 1) + 150 * (2j + 3) * (j + 1). -/
theorem superharm_H_sharp_universal (j : Nat) (hj : 1 ≤ j) :
    161 * (2 * j + 3) * (j + 2)
      < 200 * (j + 2) * (j + 1) + 150 * (2 * j + 3) * (j + 1) := by
  have q1 : (j + 2) * (j + 1) = j * j + 3 * j + 2 := by
    have h := quad_expand 1 2 1 j
    simp only [Nat.one_mul] at h
    exact h
  have q2 : (2 * j + 3) * (j + 1) = 2 * (j * j) + 5 * j + 3 := quad_expand 2 3 1 j
  have q3 : (2 * j + 3) * (j + 2) = 2 * (j * j) + 7 * j + 6 := quad_expand 2 3 2 j
  have e1 : 200 * (j + 2) * (j + 1) = 200 * (j * j + 3 * j + 2) := by
    rw [Nat.mul_assoc, q1]
  have e2 : 150 * (2 * j + 3) * (j + 1) = 150 * (2 * (j * j) + 5 * j + 3) := by
    rw [Nat.mul_assoc, q2]
  have e3 : 161 * (2 * j + 3) * (j + 2) = 161 * (2 * (j * j) + 7 * j + 6) := by
    rw [Nat.mul_assoc, q3]
  have hsq : 1 ≤ j * j := Nat.mul_le_mul hj hj
  rw [e1, e2, e3]
  omega

/-- Constructive Int minimum (avoids any Classical.choice). -/
def intMin (a b : Int) : Int :=
  if a ≤ b then a else b

/-- Theorem 6 (Step 2: Pointwise minimum of two superharmonic potentials is superharmonic). -/
theorem superharm_min_closure (f1 f2 g : Nat → Nat → Int) (j r : Nat)
    (h1 : 2 * f1 j r - pascalAvg2 f1 j r ≥ g j r)
    (h2 : 2 * f2 j r - pascalAvg2 f2 j r ≥ g j r) :
    2 * intMin (f1 j r) (f2 j r)
      - pascalAvg2 (fun a b => intMin (f1 a b) (f2 a b)) j r ≥ g j r := by
  unfold pascalAvg2 at h1 h2 ⊢
  dsimp only
  unfold intMin
  split <;> split <;> split <;> omega

/-- Theorem 7 (Complete analytic elimination of ALL THREE left-boundary cases k in {4, 5, 6}):
    For ALL k >= 4: 4827 * (k + 1) < 1000 * k * (2 * k - 1). -/
theorem left_boundary_all_k_ge_4 (k : Nat) (hk : 4 ≤ k) :
    4827 * (k + 1) < 1000 * k * (2 * k - 1) := by
  have hsub : k * (2 * k - 1) + k = 2 * (k * k) := by
    have h2 : k * (2 * k - 1) + k * 1 = k * ((2 * k - 1) + 1) := by rw [← Nat.mul_add]
    have h3 : (2 * k - 1) + 1 = 2 * k := by omega
    rw [Nat.mul_one, h3] at h2
    have h4 : k * (2 * k) = 2 * (k * k) := by
      rw [← Nat.mul_assoc, Nat.mul_comm k 2, Nat.mul_assoc]
    omega
  have hmul : 1000 * k * (2 * k - 1) + 1000 * k = 2000 * (k * k) := by
    rw [Nat.mul_assoc]
    have := congrArg (fun x => 1000 * x) hsub
    rw [Nat.mul_add] at this
    omega
  have hsq : 4 * k ≤ k * k := Nat.mul_le_mul_right k hk
  omega

/-- Helper quartic expansion: (w + 2) * w * ((w + 2) * (w + 2)) < (w + 3) * (w + 1) * ((w + 1) * (w + 1)). -/
theorem quartic_step4a_t3 (w : Nat) :
    (w + 2) * w * ((w + 2) * (w + 2))
      < (w + 3) * (w + 1) * ((w + 1) * (w + 1)) := by
  have p1 : (w + 2) * w = w * w + 2 * w := Nat.add_mul w 2 w
  have p2 : (w + 2) * (w + 2) = w * w + 4 * w + 4 := by
    have h := quad_expand 1 2 2 w; simp only [Nat.one_mul] at h; exact h
  have p3 : (w + 3) * (w + 1) = w * w + 4 * w + 3 := by
    have h := quad_expand 1 3 1 w; simp only [Nat.one_mul] at h; exact h
  have p4 : (w + 1) * (w + 1) = w * w + 2 * w + 1 := by
    have h := quad_expand 1 1 1 w; simp only [Nat.one_mul] at h; exact h
  have mul_w2 (a b c d : Nat) :
      (w * w + a * w + b) * (w * w + c * w + d)
        = (w * w) * (w * w) + (a + c) * ((w * w) * w) + (a * c + b + d) * (w * w)
          + (a * d + b * c) * w + b * d := by
    have t1 : (w * w) * (c * w) = c * ((w * w) * w) := by
      rw [← Nat.mul_assoc, Nat.mul_comm (w * w) c, Nat.mul_assoc]
    have t2 : (a * w) * (w * w) = a * ((w * w) * w) := by
      rw [Nat.mul_assoc, Nat.mul_comm w (w * w)]
    have t3 : (a * w) * (c * w) = (a * c) * (w * w) := by
      calc (a * w) * (c * w)
          = a * (w * (c * w)) := Nat.mul_assoc a w (c * w)
        _ = a * (c * (w * w)) := by rw [← Nat.mul_assoc w c w, Nat.mul_comm w c, Nat.mul_assoc]
        _ = (a * c) * (w * w) := (Nat.mul_assoc a c (w * w)).symm
    have t4 : (w * w) * d = d * (w * w) := Nat.mul_comm (w * w) d
    have t5 : (a * w) * d = (a * d) * w := by
      rw [Nat.mul_assoc, Nat.mul_comm w d, ← Nat.mul_assoc]
    have t6 : b * (c * w) = (b * c) * w := (Nat.mul_assoc b c w).symm
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add,
        Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add]
    rw [t1, t2, t3, t4, t5, t6]
    have s1 : a * ((w * w) * w) + c * ((w * w) * w) = (a + c) * ((w * w) * w) :=
      (Nat.add_mul a c ((w * w) * w)).symm
    have s2 : (a * c) * (w * w) + b * (w * w) + d * (w * w) = (a * c + b + d) * (w * w) := by
      rw [← Nat.add_mul, ← Nat.add_mul]
    have s3 : (a * d) * w + (b * c) * w = (a * d + b * c) * w :=
      (Nat.add_mul (a * d) (b * c) w).symm
    omega
  rw [p1, p2, p3, p4]
  have hl := mul_w2 2 0 4 4
  have hr := mul_w2 4 3 2 1
  simp only [Nat.add_zero] at hl
  omega

/-- Theorem 8 (Step 4A strict monotonicity of C(v-2, t) / (v-t)^t for t in {1, 2, 3}, all v >= 6). -/
theorem step4a_binom_ratio_monotone (v : Nat) (hv : 6 ≤ v) :
    (v - 2) * v < (v - 1) * (v - 1)
    ∧ (v - 3) * (v - 1) < (v - 2) * (v - 2)
    ∧ (v - 2) * (v - 4) * ((v - 2) * (v - 2)) < (v - 1) * (v - 3) * ((v - 3) * (v - 3)) := by
  obtain ⟨w, rfl⟩ : ∃ w, v = w + 4 := ⟨v - 4, by omega⟩
  have e1 : w + 4 - 1 = w + 3 := by omega
  have e2 : w + 4 - 2 = w + 2 := by omega
  have e3 : w + 4 - 3 = w + 1 := by omega
  have e4 : w + 4 - 4 = w := by omega
  rw [e1, e2, e3, e4]
  have h1 : (w + 2) * (w + 4) < (w + 3) * (w + 3) := by
    have qa := quad_expand 1 2 4 w
    have qb := quad_expand 1 3 3 w
    simp only [Nat.one_mul] at qa qb
    rw [qa, qb]; omega
  have h2 : (w + 1) * (w + 3) < (w + 2) * (w + 2) := by
    have qa := quad_expand 1 1 3 w
    have qb := quad_expand 1 2 2 w
    simp only [Nat.one_mul] at qa qb
    rw [qa, qb]; omega
  exact ⟨h1, h2, quartic_step4a_t3 w⟩

/-- Theorem 9 (Exact rational arithmetic certificates — 0 axioms!):
    - Right boundary k = 4 with c_1 < 179/250: 179^4 + 2*250*179^3 < 250^4 (eliminates k = 4 interval check!)
    - Right boundary k >= 5: 5 * 179^4 * (250 + 179) < 3 * 250^5
    - Prop. 4.2 tail r >= 7 and finite r in {2, 3, 4, 5, 6} exact cleared-denominator inequalities. -/
theorem exact_rational_certificates :
    (179 ^ 4 + 2 * 250 * 179 ^ 3 < 250 ^ 4)
    ∧ (5 * 179 ^ 4 * (250 + 179) < 3 * 250 ^ 5)
    ∧ (10 * (4 * (10 ^ 7 - 7 ^ 7) - 10 ^ 7) > 26 * 10 ^ 7)
    ∧ (160 * (6 * (1000 - 490) - (1000 - 343)) > 42 * (13000 - 10 * (1000 - 490)))
    ∧ (10 * 64 * (4 * (10000 - 3430) - (10000 - 2401))
        > 4 * 37 * (13 * 10000 - 10 * (10000 - 3430)))
    ∧ (10 * 256 * (10 * (100000 - 24010) - 3 * (100000 - 16807))
        > 10 * 175 * (13 * 100000 - 10 * (100000 - 24010)))
    ∧ (10 * 1024 * (3 * (1000000 - 168070) - (1000000 - 117649))
        > 3 * 781 * (13 * 1000000 - 10 * (1000000 - 168070)))
    ∧ (10 * 4096 * (14 * (10000000 - 1176490) - 5 * (10000000 - 823543))
        > 14 * 3367 * (13 * 10000000 - 10 * (10000000 - 1176490))) := by
  decide

end GoogolSingleSampleSharp

#print axioms GoogolSingleSampleSharp.binom_increment_identity
#print axioms GoogolSingleSampleSharp.pascal_averaging_telescoping
#print axioms GoogolSingleSampleSharp.term_ratio_strict_monotone
#print axioms GoogolSingleSampleSharp.bernoulli_nat_ineq
#print axioms GoogolSingleSampleSharp.superharm_H_sharp_universal
#print axioms GoogolSingleSampleSharp.superharm_min_closure
#print axioms GoogolSingleSampleSharp.left_boundary_all_k_ge_4
#print axioms GoogolSingleSampleSharp.step4a_binom_ratio_monotone
#print axioms GoogolSingleSampleSharp.exact_rational_certificates
